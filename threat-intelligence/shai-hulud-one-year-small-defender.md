# One Year of Shai-Hulud from a Small Defender: What We Saw, What We Ingested, and What We Claimed Wrongly

**Authors:** Patrick Duggan (DugganUSA LLC)
**Date:** December 13, 2026
**Version:** 0.9 (draft for review)
**Status:** Draft. Vendor figures are given as our coverage relayed them, with the vendor named. Each is to be checked against the vendor's own publication before version 1.0.
**License:** CC BY 4.0

## Abstract

Between late 2025 and October 2026 the Shai-Hulud family of self-propagating npm worms went through at least seven waves. The family grew from install-time credential theft that republishes the maintainer's packages, to attacks that publish through a project's own trusted build pipeline with valid provenance. It ended up planting and stealing the configuration of AI coding agents (Claude Code, Cursor, Windsurf, Kiro, Zed). We covered the family in about twenty posts. This paper rebuilds that coverage under one rule: **the date a record entered our index is not the date anyone observed the threat.** Applied to our own record, the rule leaves **two substantive first-party contributions**: a resolution of the campaign's IPFS payload host, and a correction to a public malicious-package database. It also finds **nine published claims of being first or ahead that do not hold**; when this paper was drafted, one carried a correction; all now do (§8). Everything else we published was the work of other researchers, whom we name: we redistributed it, analysed it, or ingested it. We publish the audit with the technical history, because a small defender's main value in a campaign like this is fast, honest redistribution, and we spent part of the year claiming more than that.

## 1. Why a small defender's view

Most published research on Shai-Hulud comes from vendors with registry telemetry: package-scanning firms, CI-security firms, cloud-security firms. A small threat-intelligence shop sees the campaign second-hand. It sees the indicators those vendors publish, the feeds that carry them, and its own edge, honeypots and harvesters. That position is common, since most defenders sit downstream of a handful of discoverers. It has its own failure mode: an index timestamp that precedes someone else's article looks like a lead when it is only an early ingest. We fell into that failure mode repeatedly, and this paper shows where.

## 2. Method

1. **Sources.** Our published posts on the family (live text, including appended correction notes, which take precedence over the original wording), our unpublished drafts, and our indicator corpus queried by exact value.
2. **Classification of every event.** Each event in the timeline names *who found or reported it*, and gives our role as one of: first-party observation, ingest, analysis, filing, or none. **First-party** means only our own harvester, our edge honeypots, our own scanning or resolution work, our own reverse engineering, or our own filings to public databases.
3. **Claim audit.** Every sentence in our coverage asserting priority ("first", "before", "ahead", "we caught", "we predicted") was checked against the source tags and ingestion times of the indicators it relied on.
4. **What we did not do.** We did not re-read every vendor's primary page for this draft. Vendor dates and counts below are attributed to the vendor as our coverage reported them. Version 1.0 checks each one at its source.

## 3. The family, wave by wave

Figures are the named vendor's unless stated otherwise.

| Wave | When | Found or reported by | Mechanism | Notable |
|---|---|---|---|---|
| Shai-Hulud 2.0 | late Nov 2025 | Not credited in our coverage (open question, §7) | `preinstall` → `setup_bun.js` → Bun payload; TruffleHog harvests cloud keys and GitHub/npm tokens; republishes the maintainer's other packages; injects a `discussion.yaml` workflow; exfiltrates to public repos on the victim's account | Our coverage gave "700+ packages, 27,000+ repos" (Dec 4) and "25,000+ repos, 350 accounts" (Dec 29), neither with a named source |
| Bitwarden CLI, "The Third Coming" | Apr 22, 2026 | Endor Labs (name); Socket, SafeDep, OX | Bun loader in `@bitwarden/cli` 2026.4.0, live 93 minutes; AES-256-GCM exfil to a lookalike telemetry endpoint | First wave in our record to name AI-tool configuration as a target |
| Mini Shai-Hulud (SAP) | Apr 29, 2026 | Aikido, SafeDep, Socket, StepSecurity, Wiz; attribution to TeamPCP by Wiz | `setup.mjs` → Bun; abuse of an OIDC trust path plus a leaked static token; workflow injection and republishing | **Planted `.claude/settings.json` (a SessionStart hook) and `.vscode/tasks.json` (folderOpen)**, documented by StepSecurity: the agent configuration becomes the persistence mechanism |
| TanStack wave | May 11–13, 2026 | StepSecurity, Endor Labs, Aikido, Socket, SafeDep, Microsoft Threat Intelligence, Snyk | Pull-request-target abuse → cache poisoning → OIDC token taken from runner memory; packages carried valid SLSA Build L3 provenance | 84 artifacts across 42 @tanstack packages on May 11; 416 artifacts across npm and PyPI by May 13; two CVEs added to CISA KEV |
| Megalodon / Nx Console | May 18, 2026 | SafeDep, StepSecurity, OX (Megalodon); Sophos MDR, GitHub (Nx) | Mass commits to public repos; a backdoored editor extension led into GitHub's internal repositories | 5,718 commits to 5,561 repos (vendors); the Nx stealer harvested Claude Code configuration |
| Miasma (Red Hat) | Jun 1, 2026 | Wiz Research | A compromised maintainer account pushed install-time commits | 95 versions across 32 packages in the Red Hat Cloud Services namespace. Our post called it "Mini Shai-Hulud with a new coat of paint", which is our framing; no vendor said it, and §7 leaves family membership open |
| Miasma (AsyncAPI) | Jul 14, 2026 | Researcher not named in our coverage (open question) | Published through the project's own CI with valid provenance; runs at module **load**, so `--ignore-scripts` does not stop it; encrypted second stage on IPFS | Our IPFS resolution (§4) |
| keyv / ChainDrop | Aug 4, 2026 | Datadog Security Labs, Wiz, Aikido, Orca, Cloudsmith, SafeDep, StepSecurity, Elastic, OPSWAT; OSV listed MAL-2026-11524 and MAL-2026-11963 | Maintainer account → the maintainer's own Actions published signed releases; C2 resolved from an Ethereum contract through 75 RPC endpoints with a GitHub fallback marker | Plants executable `.claude` and `.vscode` content; reads tokens from process memory. Scale figures in our coverage conflict (§7) |
| tensorlake | Oct 8, 2026 | SafeDep (8 minutes), Socket (11 minutes); Endor Labs, Aikido | `setup.mjs` → Bun; Ethereum dead-drop; republishes with fresh Sigstore provenance; a watcher wipes the home directory if the stolen token is revoked | **Steals the configuration and MCP files of Claude, Cursor, Kiro, Windsurf and Zed** |

### 3.1 The trend that matters

Over the year the family moved through three kinds of trust:

1. **The maintainer's credentials** (V2): steal a token, republish.
2. **The project's own pipeline** (TanStack, AsyncAPI, keyv, tensorlake): publish through trusted CI with valid provenance, so signature and attestation checks pass. Provenance proves *where* a package was built, not that the build was honest.
3. **The developer's AI agent** (SAP onward): plant a hook in the agent's configuration so the next session runs the attacker's code, or steal the agent's configuration and MCP credentials outright. An AI coding agent with shell access is a high-value target that most endpoint controls do not inspect.

The defensive lessons follow from that. Pinning and provenance are necessary but not enough. Disabling install scripts does not stop a load-time payload. Agent configuration files (`.claude/settings.json`, MCP configs, editor task files) belong in the same review and integrity monitoring as CI workflow files.

## 4. Our first-party contributions

Measured strictly:

1. **IPFS payload host, July 15, 2026.** Through IPFS delegated routing we resolved both AsyncAPI-Miasma second-stage payload CIDs to a single provider, 69.62.115.175 (one libp2p peer), and recorded it at confidence 90 under a campaign-specific source. Caveat recorded with it: an IPFS provider announces content it serves, and that is strong but not conclusive evidence of operator control.
2. **Correction to OpenSSF malicious-packages, October 18, 2026 (PR #1649).** The public record for the tensorlake compromise used an open-ended version range, which flagged the clean releases on either side of the malicious one. We filed the narrowing, and fixed the same error in our own package checker.

Also ours but not intelligence:
- **Curated, attributed ingests.** The tensorlake C2 domain and contract, the ChainDrop contract and a fallback marker, each verified by read-back. These distribute other researchers' findings.
- **Negative self-audits.** Our own repositories and estate were checked after the September and October waves and nothing was found. That is a result about us, not about the campaign.
- **Instruments built in response.** A blockchain-address indicator type, a repository check for planted agent configuration, and a signal in our early-warning system. Building a detector is not detecting anything.

## 5. What we claimed wrongly

Each of these appeared in a published post. None is first-party in the sense of §2.

| Post (date) | Claim | What the record shows |
|---|---|---|
| Shai-Hulud V2 (Dec 4, 2025) | We found the worm in the wild | Vendor research; the post credited no one |
| Shai-Hulud V3 (May 13, 2026) | We covered V2 while others called it isolated; anatomy written April 25 | Unsupported; the date conflicts with our own December post |
| Bitwarden CLI (Apr 27, 2026) | Exfil endpoint indexed three days before a news outlet; a sibling domain 18 days before | Both domains came from third-party feeds (ThreatFox, TweetFeed), not first-party work. Redistribution, not a lead |
| Mini Shai-Hulud (May 12, 2026) | "We indexed the variant April 29" | **Corrected 2026-11-24**: an ingest of Aikido's report. The same post's claim that feed subscribers held the signatures for twelve days, and a cited search-string record that no longer reproduces, remain uncorrected |
| SandTrout, CISA KEV, V3 posts (May 13–29, 2026) | Repeat the April 29 indexing as a receipt | Contradict our own source tag for those records |
| Megalodon (May 23, 2026) | C2 in our feed before the campaign had a name | First entered our index 2026-05-22 13:38 UTC from ThreatFox; the same post dates public disclosure to May 21 |
| Megalodon (May 23, 2026) | A 49-day lead from an ICP canister indexed March 30 | Third-party list (maltrail); coverage of actor infrastructure, not a lead on Megalodon |
| Early-warning post (May 27, 2026) | Our signal "caught its first active campaign" | It elevated after the TanStack, Nx and @antv waves, on indicators that arrived as public reporting caught up. A trailing signal, not a detection |
| keyv (Aug 6, 2026) | We named the agent-configuration execution path on May 29 and predicted the vector | StepSecurity documented agent-configuration planting in the wild on April 29 |

**Pattern.** Every one of these failures has the same shape: an ingestion timestamp, or a post date, was set against someone else's publication and read as priority. Our house rules have prohibited exactly this since July 2026. Correcting the published record (§8) is part of this work.

## 6. What a small defender is actually for

Against a campaign like this our honest value had three parts:

1. **Fast redistribution with credit.** Turning vendor disclosures into blockable indicators within hours, for people who don't buy those vendors' products, with the finder named on every record.
2. **Occasional first-party depth.** Resolving infrastructure the disclosures left implicit (the IPFS host) and fixing errors in shared public records (the OSV range).
3. **Telling defenders what to check.** Agent configuration files, load-time payloads, provenance limits.

None of those needs a priority claim, and the priority claims are what failed.

## 7. Open questions

1. Who first reported Shai-Hulud 2.0, on what date, and whose are the 700+/27,000+ and 25,000+/350 figures?
2. Who found the AsyncAPI campaign, and is the AsyncAPI "Miasma" the same family as the Red Hat "Miasma", or only the same name?
3. Has anyone outside our own record attributed ChainDrop to TeamPCP?
4. Which single named source owns the August scale figures (2,236 vs 2,212 versions; 444 vs 868+ packages)?
5. Did any part of the March 30 canister record come from our own harvester, or only from maltrail?
6. Is "V3" Endor Labs' Bitwarden wave (April 22) or the TanStack wave (May 13)? Our coverage used the label both ways.
7. Has there been a wave since October 8? Our last sweep, October 18, found none. Version 1.0 re-sweeps.

## 8. Corrections this paper requires

Done 2026-12-13: every post in §5 (ten posts, since the Megalodon claims sit on two) now carries a dated correction note at the top, with the original text left readable underneath. Each was checked by read-back: the slug and first-published date are unchanged, the note comes first, and the post is otherwise untouched. The May 12 post now carries two notes, the 2026-11-24 correction and this one.

## 9. Predictions

Entered in `predictions/ledger.jsonl`:

1. **A further wave plants or steals AI-agent configuration by 2027-06-30.** Scored by a named vendor's report of a Shai-Hulud-family or TeamPCP package that writes to or reads `.claude/`, MCP or editor-agent configuration.
2. **A wave defeats `--ignore-scripts` again by 2027-06-30**, with load-time or post-install execution outside npm lifecycle scripts. Scored by a vendor report naming the mechanism.
3. **Our own first-party share stays below one in five events.** In the 2027 edition of this timeline, fewer than 20% of events will be first-party by §2's definition. Scored by the 2027 edition. We would like to be wrong about this one.

## References

Our coverage (live text, correction notes included) at www.dugganusa.com/post/ under: shai-hulud-v2-anatomy-of-a-self-propagating-npm-worm; teampcp-s-mini-shai-hulud-hit-sap-npm-and-now-it-targets-claude-code; mini-shai-hulud-hit-npm-may-11-we-indexed-the-variant-april-29-canvas-paid-may-11-we-named-the-wa; miasma-backdoored-95-red-hat-npm-packages-it-s-mini-shai-hulud-with-a-new-coat-of-paint; three-ai-assistant-stories-in-one-afternoon-a-hijacked-coding-session-seeded-shai-hulud-into-100-re; ten-malicious-npm-packages-we-filed-are-still-installable-mini-shai-hulud-has-been-quiet-for-ten-da; tensorlake-npm-shai-hulud-steals-ai-agent-config-wipe-on-revoke. OpenSSF malicious-packages PR #1649 (github.com/ossf/malicious-packages). Vendor primaries to be linked individually in version 1.0: Aikido, Datadog Security Labs, Elastic, Endor Labs, Microsoft Threat Intelligence, OX Security, SafeDep, Snyk, Socket, Sophos, StepSecurity, Wiz Research.

## Acknowledgements

The discoverers named in §3 did the finding. This paper is about what a downstream defender should and should not claim from it.
