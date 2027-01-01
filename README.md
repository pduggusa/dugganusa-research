# DugganUSA Research Publications
<!-- dugganusa:unified-message -->
> **DugganUSA** turns scattered public threat reporting into feeds and pre-install checks a small team can use in minutes. It cites its sources, says what it does not know, and corrects itself in public.
>
> **Free API key:** <https://analytics.dugganusa.com/stix/register>. One key covers the feed, the API, the MCP servers, Edge Shield and the Checks Action. Questions: <https://docs.dugganusa.com/faq/>
<!-- /dugganusa:unified-message -->

**Docs:** https://docs.dugganusa.com/research/attack-mapping/

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17810099.svg)](https://doi.org/10.5281/zenodo.17810099)

**Author:** Patrick Duggan
**ORCID:** [0009-0001-0628-9963](https://orcid.org/0009-0001-0628-9963)
**DOI:** [10.5281/zenodo.17810099](https://doi.org/10.5281/zenodo.17810099)
**Affiliation:** DugganUSA LLC, Minnesota
**Contact:** help@dugganusa.com
**License:** CC BY 4.0 (Attribution) unless otherwise noted

---

## Built With Claude Code (Anthropic)

This research was conducted, documented, and consolidated using **[Claude Code](https://claude.ai/code)** - Anthropic's agentic AI CLI running Claude models from Claude Opus 4.5 through **Claude Opus 5.5** (`claude-opus-5-5`).

The research pipeline:

- **Multi-agent exploration** - 5 parallel agents swept 45+ research artifacts across threat intel, compliance, and methodologies
- **Evidence-backed rigor** - Every claim has receipts. Every pattern has suspended accounts. Every detection rule has measured FPR.
- **Production infrastructure** - Automated daily threat scanning, STIX 2.1 feed generation, Judge Dredd 6D compliance verification
- **Epistemic discipline** - 95% confidence caps, honest failure reporting, democratic sharing philosophy

**Platform:** Claude Code CLI + Claude Opus (4.5 through 5.5)
**Methodology:** Human-AI collaboration with autonomous multi-agent research sweeps
**Infrastructure:** Azure Container Apps, Cloudflare, STIX/TAXII feeds

---

## Research Portfolio

Every paper below exists in this repository. Its **standing** comes from the self-audit of December 13, 2026 (table further down), not from the paper's own claims.

### Threat Intelligence

| Publication | Standing after self-audit |
|-------------|---------------------------|
| [Supply Chain Attack Detection: Patterns 38-47](./threat-intelligence/pattern-38-supply-chain-attacks.md) | Patterns hold and run in production (GitHub Hunt). Ground truth corrected: 4 suspended accounts, not 5 |
| [Threat Actor Attribution at Scale](./threat-intelligence/threat-actor-attribution-at-scale.md) | Dated snapshot; dataset retired with its service, attribution leaned on third-party scores |
| [Automated Threat Intelligence Architecture](./threat-intelligence/automated-threat-intelligence-architecture.md) | Historical: describes a system retired 2026-12-12 |
| [Daily report, 2025-12-04](./threat-intelligence/daily-reports/2025-12-04-volley.md) | Severity breakdown does not add up (162 vs 128) |
| [Ahead of KEV Is Not Ahead of the Public](./threat-intelligence/ahead-of-kev-is-not-ahead-of-the-public.md) | New 2026-12-14: five of our own lead claims refuted and corrected; four rules that now gate every lead claim |

### Detection Rules

| Rule set | Standing |
|----------|----------|
| [DugganUSA Detection Rules](./detection-rules/) | 17 rules live via the API; 7 documented here. False-positive rates (under 1% to 20%) match the live API. "94.04% precision after curation" unverified |

### Compliance Frameworks

| Framework | Standing |
|-----------|----------|
| [Judge Dredd 6D Verification](./compliance-frameworks/judge-dredd-6d.md) | 95% cap and the published 19.7% false-positive rate hold; "99.5% public" does not; scores not re-measured |

### Methodologies

| Framework | Standing |
|-----------|----------|
| [How Many Dimensions Are Enough?](./methodologies/how-many-dimensions.md) | New 2027-01-01: our own predictor **failed** its replay and its 22% is explained; a better lead is unproven; five predictions registered, judged by 2027-07-08. No novelty claim |
| [Did We See the AI Attackers First? A Pre-Registered Audit](./methodologies/preregistered-lead-claim-audit.md) | New 2026-12-22: pre-registered, adversarial, receipts only. **Partly holds:** looking early (2025-11-06), one weak observation, not first |
| [Edge Decoys Feeding a Public Blocklist](./methodologies/edge-decoys-to-public-blocklist.md) | New 2026-12-14: dated method note; decoy trips published at confidence 95; cannot tell a model from a person |
| [Reconciling a Partly Redacted Release in 35 Minutes](./methodologies/reconciling-a-redacted-release-in-35-minutes.md) | New 2026-12-23: inventory, redaction census, documents the release names but lacks, and a negative control that threw out our own fill method. Effort ledger: 2.8% of commits |
| [Measuring Revisions to a Government Document Release](./methodologies/measuring-revisions-to-a-government-document-release.md) | **Holds.** Denominators, Wilson intervals, dated copy. The model for the rest |
| [Indicator Labels v1.0](./methodologies/indicator-labels.md) | Specification, in production (canonical page on docs.dugganusa.com) |
| [PreCrime for Security](./methodologies/precrime-security-methodology.md) | **Headline claim corrected (v2.2).** The "novel" C2s came from ThreatFox; ethical argument holds |
| [Convergent Evolution Metrics (8D)](./methodologies/factorial-validation-8d.md) | **"40,320x" withdrawn** (permutations are not evidence); "95% confirmation" unverified |
| [Interstellar Engineering Analysis v1.5](./methodologies/interstellar-engineering-analysis.md) | Post-encounter scoring (§9.10): five predictions falsified, one partial, two extended to 2027-06-30; a JPL-confirmation claim marked wrong in place. Did not meet its own bar |
| [Markov Novelty Classification (second stage)](./methodologies/markov-novelty-classification-second-stage.md) | Runs in production; corpus figures are dated; FPGA latency is design arithmetic |
| [Bloom Filter Novelty Trigger (L1)](./methodologies/bloom-filter-novelty-trigger-l1.md) | Honest survey; hardware figures from vendor literature; nothing built |
| [Bloom-Markov Syndrome Prefilter (QEC)](./methodologies/bloom-markov-syndrome-prefilter-qec.md) | Honest survey and argument; nothing built |
| [AIPM: AI Presence Management](./methodologies/aipm-ai-presence-management.md) | Method holds; audits run in production |
| [The CERN Method: Signal Detection at Scale](./methodologies/cern-signal-detection-at-scale.md) | Method holds; corpus size dated (7.4M then, 49.4M now) |
| [PsyOps Detection Framework](./methodologies/psyops-detection-framework.md) | A scoring method; no accuracy claim and no validation set |
| [D&D Threat Taxonomy](./methodologies/dnd-threat-taxonomy.md) | Dated snapshot (December 2025) |
| [Story Density Analyzer](./methodologies/story-density-analyzer.md) | Ratio arithmetic holds on one post; engagement figures unverified |

### Not yet written

Earlier versions of this README listed these as "Ready" or "Published". None was ever committed to this repository. They are candidates, not papers:

- [One Year of Shai-Hulud from a Small Defender](./threat-intelligence/shai-hulud-one-year-small-defender.md) — **draft v0.9**: two first-party contributions, nine of our own priority claims refuted and corrected; vendor figures not yet checked against each primary source
- FDA 510(k) compliance-as-code
- Case studies: Canada residential proxy investigation; Singapore health monitoring; Pattern 28 TLS honeypot (a documented failure)

---

## Self-Audit (December 13, 2026)

Every headline claim was re-checked against live data, public records and the papers' own text. Each corrected paper carries a dated "Self-audit" section; original text is left as published.

| Claim | Where | Verdict | Evidence |
|-------|-------|---------|----------|
| 8 C2 servers "absent from all public blocklists"; 75% / 88.9% novel | PreCrime | **Refuted** | The paper's input was ThreatFox, a public blocklist; "novel" meant no GitHub code-search hits; n = 9 |
| Third-party reputation verdicts published | PreCrime | **Removed** | That service's terms do not permit publishing its verdicts |
| 40,320x validation strength | Factorial 8D | **Refuted** | 8! counts orderings of checks, not evidence |
| 95% external confirmation | Factorial 8D | Unverified | No denominator or dataset |
| 5 suspended accounts as ground truth | Pattern 38 | **Corrected to 4** | anuxagfr returned HTTP 200 on 2026-12-13 |
| 128 accounts = 8 + 26 + 120 + 8 | Daily report | **Refuted** | Sums to 162 |
| 13 detection rules | Rules | Stale | 17 live via the API |
| 99.5% public files | Dredd 6D, README | **Refuted** | Our main code repository is private by policy |
| 7 papers "Ready" | README | **Refuted** | Never committed |
| 3-second detection-to-publication | Architecture | Retired | System decommissioned 2026-12-12 |
| 305 IPs, 5 actors, 90%+ confidence | Attribution | Unverifiable | Dataset retired, no snapshot |
| 1,422 IPs, 243 Divine tier | D&D | Dated snapshot | No saved split |
| 8m 26s session, 0.3% bounce | Story density | Unverifiable | No analytics record |
| 94.04% precision after curation | Rules | Unverifiable | No evaluation set |
| 7.4M documents | CERN | Stale | 34.0M on 2026-12-22 (down from 49.4M: 18M repeated daily copies of one registry deleted 2026-12-17) |
| 3I/ATLAS: 4 of 7 predictions = compelling | Interstellar | **Not met** | 0 confirmed; scored in full 2026-12-13 (see the predictions ledger) |
| Revisions: 20/521 = 3.8% (Wilson 2.5 to 5.9%) | Revisions | Holds | Arithmetic and method re-checked |
| Rule false-positive rates under 1% to 20% | Rules | Holds | Match the live API |
| Five lead claims (Cisco FMC, Kemp, three Cyber Av3ngers posts) | Blog | **Refuted 2026-12-14** | Compared with KEV, not the earliest public PoC; a copied third-party "first seen". See the new paper |

What we changed because of it: every figure in this README now carries a date and a live endpoint, predictions get a scoring date when they ship, and an ingest timestamp is never presented as a detection date.

**Predictions ledger:** every dated prediction in these papers, append-only, with its scoring method and verdict: [predictions/](./predictions/). Falsified predictions stay published as falsified.

---

## Current Figures (December 13, 2026)

- **Corpus:** 34.0M documents across 89 indexes, 2.50M indicators (2026-12-22) (live: https://analytics.dugganusa.com/api/v1/search/stats)
- **Feed uniqueness against ThreatFox:** measured weekly by stratum with sample sizes (live: https://analytics.dugganusa.com/api/v1/feed-uniqueness). On 2026-12-13 the GitHub Hunt stratum was 100 of 100 sampled records not in ThreatFox
- **Papers in this repository:** 17 (13 methodology and threat-intelligence papers, 1 compliance paper, 1 detection-rule set, 1 daily report, 1 specification)

---

## Support this work

The research is free and stays free. If it is useful to you, the feed that pays for it is at https://analytics.dugganusa.com/pricing (free key, Pro, Enterprise, and DUSA for Microsoft Defender in Azure Marketplace).

## Citation

If you use this research, please cite the concept DOI (always the latest release) or a specific version DOI from Zenodo:

> Duggan, P. *DugganUSA Threat Intelligence Research.* DugganUSA LLC. Zenodo. https://doi.org/10.5281/zenodo.17810099

Or use the `CITATION.cff` file in the repository root. Repository: https://github.com/pduggusa/dugganusa-research

---

## Sharing

> "Detection catches known-bad. Sharing catches everyone else's unknown-bad."

This research is free and open under CC BY 4.0: commercial use requires attribution only. Our main code repository is private; our research and documentation are public.

**Epistemic humility:** 95% confidence cap. Nothing is 100%, and when we are wrong we publish it here.

---

**Last updated:** December 13, 2026 (v2.13.0, self-audit)
