#!/usr/bin/env node
// predictions/check.js: validate the ledger and report what is due. Zero dependencies.
//   node predictions/check.js            validate + summary; exit 1 on an invalid line, 0 otherwise
//   node predictions/check.js --table    print the Markdown status table for predictions/README.md
//   node predictions/check.js --json     machine summary (the Dredd check reads the same rules)
// Rules: append-only (a prediction id appears once as 'prediction'); a score must follow its prediction;
// open-extended needs new_resolves_by later than the date it extends; overdue = no live verdict and the
// effective resolves_by is before today (UTC).
'use strict';
const fs = require('fs');
const path = require('path');

const FILE = path.join(__dirname, 'ledger.jsonl');
const DATE = /^\d{4}-\d{2}-\d{2}$/;
const FINAL = new Set(['confirmed', 'falsified', 'partial', 'unscorable']);

function load(text) {
  const errors = [];
  const preds = new Map();
  const lines = text.split('\n');
  lines.forEach((raw, i) => {
    const line = raw.trim();
    if (!line) return;
    let e;
    try { e = JSON.parse(line); } catch (_) { errors.push(`line ${i + 1}: not JSON`); return; }
    const at = `line ${i + 1} (${e.id || '?'})`;
    if (e.event === 'prediction') {
      for (const k of ['id', 'paper', 'locator', 'quote', 'made_on', 'resolves_by', 'resolves_by_basis', 'how_to_score']) if (!e[k]) errors.push(`${at}: missing ${k}`);
      if (!/^[a-z0-9][a-z0-9-]{2,79}$/.test(e.id || '')) errors.push(`${at}: bad id`);
      if (!DATE.test(e.made_on || '') || !DATE.test(e.resolves_by || '')) errors.push(`${at}: dates must be YYYY-MM-DD`);
      if (!['stated', 'proposed'].includes(e.resolves_by_basis)) errors.push(`${at}: resolves_by_basis`);
      if (preds.has(e.id)) errors.push(`${at}: prediction stated twice (append a score instead)`);
      else preds.set(e.id, { ...e, scores: [] });
    } else if (e.event === 'score') {
      const p = preds.get(e.id);
      if (!p) { errors.push(`${at}: score before (or without) its prediction`); return; }
      if (!['confirmed', 'falsified', 'partial', 'unscorable', 'open-extended'].includes(e.status)) errors.push(`${at}: status`);
      if (!DATE.test(e.scored_on || '')) errors.push(`${at}: scored_on`);
      if (!e.evidence) errors.push(`${at}: evidence required`);
      if (e.status === 'open-extended') {
        const prev = effectiveDue(p);
        if (!DATE.test(e.new_resolves_by || '') || e.new_resolves_by <= prev) errors.push(`${at}: open-extended needs new_resolves_by after ${prev}`);
      }
      p.scores.push(e);
    } else errors.push(`${at}: unknown event`);
  });
  return { preds: [...preds.values()], errors };
}

function effectiveDue(p) {
  let due = p.resolves_by;
  for (const s of p.scores) if (s.status === 'open-extended') due = s.new_resolves_by;
  return due;
}
function verdict(p) {
  const live = p.scores.filter((s) => !p.scores.some((t) => t.supersedes === s.scored_on));
  const last = live[live.length - 1];
  return last && FINAL.has(last.status) ? last.status : 'open';
}
function summarize(preds, today = new Date().toISOString().slice(0, 10)) {
  const rows = preds.map((p) => ({ id: p.id, paper: p.paper, due: effectiveDue(p), status: verdict(p), basis: p.resolves_by_basis }));
  const overdue = rows.filter((r) => r.status === 'open' && r.due < today);
  const counts = rows.reduce((a, r) => ((a[r.status] = (a[r.status] || 0) + 1), a), {});
  return { today, total: rows.length, counts, overdue, rows };
}

module.exports = { load, summarize, effectiveDue, verdict };

if (require.main === module) {
  const { preds, errors } = load(fs.readFileSync(FILE, 'utf8'));
  const s = summarize(preds);
  if (process.argv.includes('--json')) { console.log(JSON.stringify({ errors, ...s }, null, 1)); process.exit(errors.length ? 1 : 0); }
  if (process.argv.includes('--table')) {
    console.log('| Prediction | Paper | Resolves by | Status |\n|---|---|---|---|');
    for (const r of s.rows.sort((a, b) => a.due.localeCompare(b.due))) {
      const flag = r.status === 'open' && r.due < s.today ? ' **(overdue)**' : '';
      console.log(`| \`${r.id}\` | [${path.basename(r.paper, '.md')}](../${r.paper}) | ${r.due}${r.basis === 'proposed' ? ' (proposed)' : ''} | ${r.status}${flag} |`);
    }
    process.exit(0);
  }
  for (const e of errors) console.log(`INVALID ${e}`);
  console.log(`${s.total} predictions: ${Object.entries(s.counts).map(([k, v]) => `${v} ${k}`).join(', ')}. Overdue: ${s.overdue.length}.`);
  for (const r of s.overdue) console.log(`  OVERDUE ${r.id} (due ${r.due})`);
  process.exit(errors.length ? 1 : 0);
}
