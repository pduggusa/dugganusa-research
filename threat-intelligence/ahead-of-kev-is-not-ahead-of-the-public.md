# Ahead of KEV Is Not Ahead of the Public: Five Lead Claims We Refuted

**Author:** Patrick Duggan, DugganUSA LLC (ORCID 0009-0001-0628-9963)
**Version:** 1.0
**Date:** 2026-12-14 (v1.0)
**License:** CC BY 4.0

## Abstract

A small threat-intelligence operation published five claims that it had held indicators or exploits "ahead" of a
public comparator. All five passed the checks in use at the time and all five were wrong. Two compared our exploit
records with CISA's Known Exploited Vulnerabilities catalog (KEV) instead of with the earliest public proof of concept;
three relied on a "first seen" timestamp that our own pipeline had copied from a third-party feed. Each claim was
re-verified by an independent agent pass on 2026-12-14 and corrected in place on the published post with a dated note.
This paper records the five cases, the timestamps side by side, and four rules that now gate any lead claim we make.

## 1. The rule we already had

Since 2026-07-19 our rule has been that ingest time is not detection time: a lead claim needs either a first-party
receipt (our own scanning, honeypot or harvesting) that predates the comparator, or independent corroboration that
predates it. The five cases below met the letter of that rule. They show where it was not enough.

## 2. Cases

| # | Claim as published | Our record | Comparator used | Earliest public artifact | Verdict |
|---|---|---|---|---|---|
| 1 | Cisco FMC CVE-2026-20079: weaponized PoC in our feed 32 days before KEV | exploit-harvester, 2026-08-08 | KEV dateAdded 2026-09-09 | Public PoC repository created 2026-03-28 (later renamed); vendor advisory 2026-03-04 | Refuted: indexed 133 days after the PoC was public |
| 2 | Kemp LoadMaster CVE-2026-8037: exploit in our corpus 29 days before KEV | exploit-harvester, 2026-07-09 | KEV dateAdded 2026-08-07 | watchTowr full pre-auth RCE write-up 2026-06-29 | Refuted: 10 days after the public write-up (PoC indexed about 6 hours after its own creation) |
| 3–5 | Three posts: we held Cyber Av3ngers water-plant C2 infrastructure 30 days before CISA | PreCog records, "first seen 2026-03-05 20:44 UTC" | CISA advisory | ThreatFox listing at 20:44:02 UTC the same day; URLhaus 20:45:05 UTC | Refuted: the timestamp was ThreatFox's; ThreatFox and URLhaus attribute the domain to ClearFake, not Cyber Av3ngers |

All five posts now open with a dated correction note (2026-12-14); the original text is kept below the note.

## 3. What went wrong, and the rules that replace it

1. **Compare against the earliest public artifact, not KEV.** KEV records when CISA catalogued exploitation, often weeks
   after a working exploit was public. Beating KEV measures CISA's latency, not ours. Before any lead line we now find
   the earliest public PoC, write-up or advisory and compare with that. Fast indexing of public work is a real
   capability; it is stated as "indexed within N hours", never as "ahead".
2. **Follow repository renames.** A harvested repository's current name can be months younger than the repository.
   Case 1's PoC looked recent under its new owner; its GitHub repository id and `created_at`, read through the redirect,
   gave the true date.
3. **A copied clock is not our clock.** Until its first-party worker shipped on 2026-10-27, our PreCog pipeline read
   only third-party feeds and copied each feed's own `first_seen` into its records. Every PreCog "first seen" before that
   date is a third-party timestamp, and every claim resting on one is suspect until re-verified. That re-verification
   is under way.
4. **Our own echo is not a second source.** Records we re-published to a community platform and then re-ingested look
   like independent corroboration and are not.

## 4. Limitations

The verification was done by our own tooling and agents, not by an outside party. Comparator dates are from public
records (CISA KEV JSON, vendor advisories, GitHub repository metadata, ThreatFox and URLhaus). Other lead claims in
our archive have not all been re-checked under these four rules; the PreCog class (rule 3) is the next pass.

## 5. Related

- Indicator Labels 1.1 (this repository): every indicator we publish now carries the lane it came from (observed,
  curated or feed), so a feed record cannot be read as an observation.
- Self-audit tables in this repository's README.
