# Predictions ledger

Every prediction our published research makes, with the date by which it can be judged and how to judge it.
Started 2026-12-13, after our own scorecard on the 3I/ATLAS paper found 0 of 7 predictions confirmed.

## Rules

1. **Append-only.** `ledger.jsonl` holds events. A prediction is stated once, quoted as published. Its outcome is a
   later `score` event. Nothing is edited or deleted. A rescoring is a new event that names the one it `supersedes`.
2. **Every prediction gets a date.** If the paper gave none, the ledger proposes one and marks it
   `resolves_by_basis: proposed`, so you can see which deadlines we chose after the fact.
3. **Every verdict carries its evidence**: a link or a query someone else can rerun.
4. **Unscorable is a verdict.** A claim no observation could settle is recorded as unscorable, with the reason.
   It is not dropped and it is not softened.
5. **Overdue is visible.** A prediction past its date with no verdict is flagged here and by our own
   automated check (Judge Dredd `predictions-overdue`), which reads this public file.
6. **Extending a deadline is an event** (`open-extended`) with a reason and a new date, never a quiet edit.

Validate and list what is due: `node predictions/check.js` (no dependencies). Schema: `ledger.schema.json`.

## How it was built

A first pass read every paper in this repository for claims about the future, including design targets a later
measurement could check. Each quote was checked against the paper text, and its `made_on` date taken from the
first commit containing the sentence (or the paper's header date, where earlier). Statuses at creation came only
from the papers' own text: scorecards, corrections and the v2.13.0 self-audit.

## Status

| Prediction | Paper | Resolves by | Status |
|---|---|---|---|
| `interstellar-p1-closest-approach-tightens` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-03-16 | unscorable |
| `interstellar-p5-parker-images-withheld` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-03-16 | falsified |
| `interstellar-v10-hill-radius-targeting` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-03-16 | falsified |
| `interstellar-v10-daughter-objects` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-03-16 | falsified |
| `interstellar-v10-trajectory-adjustment` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-03-16 | falsified |
| `interstellar-p2-second-nga-event` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-03-30 | falsified |
| `interstellar-p6-non-gravitational-exit` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 | partial |
| `interstellar-p7-loeb-rank-5` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 | falsified |
| `interstellar-juno-information-management` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 | unscorable |
| `interstellar-v10-jet-120-thrust-geometry` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 (proposed) | unscorable |
| `interstellar-v10-spin-up-mode-switching` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 (proposed) | unscorable |
| `interstellar-v10-nickel-outer-shell-repair` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 (proposed) | unscorable |
| `interstellar-v10-water-attitude-thrusters` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 (proposed) | unscorable |
| `interstellar-v10-ice-camouflage` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 (proposed) | unscorable |
| `interstellar-v10-anti-tail-thermal-venting` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 (proposed) | unscorable |
| `interstellar-v10-no-new-physics` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2026-05-15 (proposed) | unscorable |
| `attribution-asn-block-catches-future-ips` | [threat-actor-attribution-at-scale](../threat-intelligence/threat-actor-attribution-at-scale.md) | 2026-11-02 (proposed) | unscorable |
| `architecture-cost-at-10x-volume` | [automated-threat-intelligence-architecture](../threat-intelligence/automated-threat-intelligence-architecture.md) | 2026-11-02 (proposed) | unscorable |
| `precrime-no-minority-report-for-infrastructure` | [precrime-security-methodology](../methodologies/precrime-security-methodology.md) | 2026-12-08 (proposed) | falsified |
| `revisions-background-sweep-11-days` | [measuring-revisions-to-a-government-document-release](../methodologies/measuring-revisions-to-a-government-document-release.md) | 2026-12-23 | open |
| `aipm-structure-compounds` | [aipm-ai-presence-management](../methodologies/aipm-ai-presence-management.md) | 2027-03-12 (proposed) | open |
| `psyops013-campaign-scores-76-95` | [dugganusa-013-psyops-campaign](../detection-rules/dugganusa-013-psyops-campaign.md) | 2027-06-30 (proposed) | open |
| `psyops013-legit-traffic-0-40` | [dugganusa-013-psyops-campaign](../detection-rules/dugganusa-013-psyops-campaign.md) | 2027-06-30 (proposed) | open |
| `psyops013-false-positive-classes-below-76` | [dugganusa-013-psyops-campaign](../detection-rules/dugganusa-013-psyops-campaign.md) | 2027-06-30 (proposed) | open |
| `story-density-predicts-engagement` | [story-density-analyzer](../methodologies/story-density-analyzer.md) | 2027-06-30 (proposed) | open |
| `story-density-psyops-post-engagement-targets` | [story-density-analyzer](../methodologies/story-density-analyzer.md) | 2027-06-30 (proposed) | open |
| `psyops-fpr-under-10pct` | [psyops-detection-framework](../methodologies/psyops-detection-framework.md) | 2027-06-30 (proposed) | open |
| `psyops-posts-hit-120-9` | [psyops-detection-framework](../methodologies/psyops-detection-framework.md) | 2027-06-30 (proposed) | open |
| `dnd-reduces-cognitive-load` | [dnd-threat-taxonomy](../methodologies/dnd-threat-taxonomy.md) | 2027-06-30 (proposed) | open |
| `interstellar-p3-outgassing-increases` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2027-06-30 | open |
| `interstellar-p4-jet-geometry-changes` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2027-06-30 | open |
| `interstellar-juice-pep-metallic-nanoparticles` | [interstellar-engineering-analysis](../methodologies/interstellar-engineering-analysis.md) | 2027-06-30 (proposed) | open |
| `blocks-neighbor-named-lift` | [how-many-dimensions](../methodologies/how-many-dimensions.md) | 2027-07-08 | open |
| `blocks-neighbor-named-same-kind` | [how-many-dimensions](../methodologies/how-many-dimensions.md) | 2027-07-08 | open |
| `blocks-neighbor-named-blind` | [how-many-dimensions](../methodologies/how-many-dimensions.md) | 2027-07-08 | open |
| `blocks-degree-8-memory-blind` | [how-many-dimensions](../methodologies/how-many-dimensions.md) | 2027-07-08 | open |
| `blocks-logistic-blind` | [how-many-dimensions](../methodologies/how-many-dimensions.md) | 2027-07-08 | open |
| `qec-bloom-retires-70-80pct` | [bloom-markov-syndrome-prefilter-qec](../methodologies/bloom-markov-syndrome-prefilter-qec.md) | 2027-12-31 (proposed) | open |
| `qec-deep-decoder-residual-5pct` | [bloom-markov-syndrome-prefilter-qec](../methodologies/bloom-markov-syndrome-prefilter-qec.md) | 2027-12-31 (proposed) | open |
| `qec-order-of-magnitude-throughput` | [bloom-markov-syndrome-prefilter-qec](../methodologies/bloom-markov-syndrome-prefilter-qec.md) | 2027-12-31 (proposed) | open |
| `qec-prefilter-latency-115ns` | [bloom-markov-syndrome-prefilter-qec](../methodologies/bloom-markov-syndrome-prefilter-qec.md) | 2027-12-31 (proposed) | open |
| `markov-novelty-l1-saturates-in-minutes` | [markov-novelty-classification-second-stage](../methodologies/markov-novelty-classification-second-stage.md) | 2027-12-31 (proposed) | open |
| `markov-stage2-under-500ns` | [markov-novelty-classification-second-stage](../methodologies/markov-novelty-classification-second-stage.md) | 2027-12-31 (proposed) | open |
| `markov-hmm-budget-closes` | [markov-novelty-classification-second-stage](../methodologies/markov-novelty-classification-second-stage.md) | 2027-12-31 (proposed) | open |
| `markov-orthogonal-failure-modes` | [markov-novelty-classification-second-stage](../methodologies/markov-novelty-classification-second-stage.md) | 2027-12-31 (proposed) | open |
| `bloom-l1-latency-under-20ns` | [bloom-filter-novelty-trigger-l1](../methodologies/bloom-filter-novelty-trigger-l1.md) | 2027-12-31 (proposed) | open |
| `bloom-l1-saturates-without-second-stage` | [bloom-filter-novelty-trigger-l1](../methodologies/bloom-filter-novelty-trigger-l1.md) | 2027-12-31 (proposed) | open |
| `p38-individual-patterns-become-commodity` | [pattern-38-supply-chain-attacks](../threat-intelligence/pattern-38-supply-chain-attacks.md) | 2027-12-31 (proposed) | unscorable |
| `markov-pbg-weekly-retrain` | [markov-novelty-classification-second-stage](../methodologies/markov-novelty-classification-second-stage.md) | 2028-12-31 (proposed) | open |
| `psyops-recognition-gives-immunity` | [psyops-detection-framework](../methodologies/psyops-detection-framework.md) | 2028-12-31 (proposed) | unscorable |
| `aipm-llms-replace-search` | [aipm-ai-presence-management](../methodologies/aipm-ai-presence-management.md) | 2028-12-31 (proposed) | unscorable |
| `qec-decoder-binding-before-physics` | [bloom-markov-syndrome-prefilter-qec](../methodologies/bloom-markov-syndrome-prefilter-qec.md) | 2030-12-31 (proposed) | unscorable |
| `qec-decoder-crossover-100-1000-lq` | [bloom-markov-syndrome-prefilter-qec](../methodologies/bloom-markov-syndrome-prefilter-qec.md) | 2030-12-31 (proposed) | open |
| `qec-error-ceiling-moves-upward` | [bloom-markov-syndrome-prefilter-qec](../methodologies/bloom-markov-syndrome-prefilter-qec.md) | 2030-12-31 (proposed) | unscorable |
