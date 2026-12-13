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

This repository contains peer-review-ready research from DugganUSA's threat intelligence and security automation work. All research is evidence-backed with production validation.

### Threat Intelligence (Tier 1 - High Impact)

| Publication | Status | Venue Target | Evidence |
|-------------|--------|--------------|----------|
| [Supply Chain Attack Detection: Patterns 38-43](./threat-intelligence/pattern-38-supply-chain-attacks.md) | Ready | USENIX Security, IEEE S&P | 5 suspended GitHub accounts |
| [Shai-Hulud V2: Self-Propagating npm Worm Analysis](./threat-intelligence/shai-hulud-npm-worm.md) | Ready | NDSS, ACM CCS | 700+ compromised packages |
| [Threat Actor Attribution at Scale](./threat-intelligence/threat-actor-attribution.md) | Published | Whitepaper | 305 IPs, 5 actors, 90%+ confidence |
| [Automated Threat Intelligence Architecture](./threat-intelligence/automated-threat-intel-architecture.md) | Published | Whitepaper | 3-second detection-to-publication |

### Detection Rules (Tier 1 - Immediately Deployable)

| Rule Set | Rules | Formats | FPR Range |
|----------|-------|---------|-----------|
| [DugganUSA Detection Rules](./detection-rules/) | 13 | Sigma, Splunk, KQL, JSON | <1% - 20% |

Production-tested on 1,500+ blocked IPs with 94.04% precision after curation.

### Compliance Frameworks (Tier 2 - Novel Methodology)

| Framework | Novelty | Status |
|-----------|---------|--------|
| [Judge Dredd 6D Verification](./compliance-frameworks/judge-dredd-6d.md) | Compliance-as-code with ethical metrics | Production |
| [FDA 510(k) Automation](./compliance-frameworks/fda-510k-automation.md) | Healthcare device compliance-as-code | 95% self-scored readiness (not an FDA determination) |

### Methodologies (Tier 2 - Original Frameworks)

| Framework | Innovation | Validation |
|-----------|------------|------------|
| [Indicator Labels v1.0](./methodologies/indicator-labels.md) | Open label set for threat-feed provenance: lane, exact vs range, origin, two clocks; explicit "unknown" in every set | In production in the DugganUSA feed and Sentinel/Defender cases (2026-12-13) |
| [D&D Threat Taxonomy](./methodologies/dnd-threat-taxonomy.md) | Gamified threat classification (CR 0-30+) | 1,422 IPs, 243 Divine-tier |
| [Story Density Analyzer (120.9 Ratio)](./methodologies/story-density-analyzer.md) | Quantified engagement in technical writing | 8m 26s avg session, 0.3% bounce |
| [PsyOps Detection Framework](./methodologies/psyops-detection-framework.md) | 20-point manipulation scoring | 95% confidence cap |
| [Convergent Evolution Metrics](./methodologies/factorial-validation-8d.md) | 8D validation with factorial strength | 40,320x cross-validation |
| [Interstellar Engineering Analysis v1.4](./methodologies/interstellar-engineering-analysis.md) | Engineering-first methodology for ISO assessment | 3I/ATLAS: 7 falsifiable Jupiter predictions. **Scored Dec 13, 2026 (v1.4): 0 confirmed, 1 falsified, 6 unconfirmed. Did not meet its own bar.** |
| [The CERN Method: Signal Detection at Scale](./methodologies/cern-signal-detection-at-scale.md) | CERN pipeline applied to intelligence analysis, Ma'at Standard | 7.4M docs, 95% confidence cap |

### Case Studies (Supporting Evidence)

| Case | Type | Outcome |
|------|------|---------|
| [Canada Residential Proxy Investigation](./case-studies/canada-proxy-scraping.md) | OSINT | Layer3 Intel attribution (95% confidence) |
| [Singapore Health Monitoring](./case-studies/singapore-health-monitoring.md) | Post-breach surveillance | Statistical anomaly (+32.9σ) |
| [Pattern 28 TLS Honeypot](./case-studies/pattern-28-tls-honeypot.md) | Defensive research | Documented failure (honest reporting) |

---

## Academic Metrics

**Total Research Artifacts:** 45+
**Publication-Ready:** 60%+
**Novel Contributions:** 6 highly novel, 2 moderately novel
**Evidence Base:** 1,500+ blocked IPs, 305 attributed, 5 threat actors identified
**Production Validation:** All research tested in live environment

---

## Citation

If you use this research, please cite:

```bibtex
@software{duggan2025butterbot,
  author = {Duggan, Patrick},
  title = {DugganUSA Threat Intelligence Research},
  year = {2025},
  publisher = {Zenodo},
  url = {https://github.com/patrickduggan/enterprise-extraction-platform},
  orcid = {0009-0001-0628-9963}
}
```

Or use the `CITATION.cff` file in the repository root.

---

## Submission Roadmap

### Tier 1 Venues (High Impact)
- **USENIX Security** - Pattern 38-43 supply chain research
- **IEEE S&P** - Threat actor attribution methodology
- **NDSS** - Shai-Hulud npm worm analysis
- **ACM CCS** - Automated threat intelligence architecture

### Tier 2 Venues (Domain-Specific)
- **RAID** - Detection rules with measured FPR
- **IEEE TDSC** - Compliance-as-code (Judge Dredd 6D)
- **CHI** - Story density engagement framework

### Industry Publications
- **Black Hat / DEF CON** - Live demos of detection patterns
- **BSides** - Compliance automation talks
- **SANS Reading Room** - Detection rule whitepapers

---

## Democratic Sharing Philosophy

> "Detection catches known-bad. Sharing catches everyone else's unknown-bad. Together we're unstoppable."

All research is free and open. Commercial use requires attribution only.

**Trust Arbitrage Score:** 7.1x (evidence-to-claims ratio)
**Democratic Sharing Score:** 99.5% public files
**Epistemic Humility:** 95% confidence cap (never claim 100%)

---

**Last Updated:** December 3, 2025
**Version:** 1.0
