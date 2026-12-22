# Did We See the AI Attackers First? A Pre-Registered Audit of Our Own Lead Claim

**Author:** Patrick Duggan, DugganUSA LLC (ORCID 0009-0001-0628-9963)
**Written with:** Claude (Anthropic), amanuensis
**Version:** 1.0
**Date:** 2026-12-22
**License:** CC BY 4.0

## Thesis

Before ARTEX was disclosed (CrowdStrike, 2026-10-07: an operator running an AI coding agent against at least nine South
Korean banks), DugganUSA's own instruments were already watching attackers use AI agents, and we were ahead of the public.

## Conclusion, briefly

Partly true. We were looking for AI adversaries, in public, 335 days before the disclosure. Our instruments recorded one
relevant artifact before the disclosure and nobody noticed it. We were not ahead of the public, and we were not the only ones
watching.

## Method

1. **Pre-registration.** The four claims, the verdict rules and what counts as a receipt were written down and dated before
   any data was read. Criteria were not changed afterward; corrections were added as dated amendments.
   - C1, intent: a dated artifact shows we were looking for attackers using AI.
   - C2, observation: our own instrument recorded AI-agent-driven offensive activity or infrastructure. Someone else's report
     entering our index does not count; the time a record entered an index is not a detection.
   - C3, lead: our record is earlier than the earliest public artifact on the same activity.
   - C4, exclusivity: nobody else publicly described the pattern earlier.
2. **What counts as a receipt.** Server-set timestamps only: git commits whose author and committer dates agree, publishing
   platform first-published dates, record timestamps written by the instrument at the time (not by a later backfill), GitHub
   pull request times. Memory files, notes and recollection are claims, not receipts.
3. **Adversarial reading.** An AI agent was told to assume the thesis false until a receipt said otherwise, and to report
   refuting receipts with the same weight as supporting ones.
4. **Two rounds.** Round 1 read one repository and the published blog. The author objected that it was too quick and too
   narrow, so round 2 read every repository on the account, the full edge block and decision logs, AI-presence audit records
   and the daily GitHub hunt records. Two further passes read the author's book repository and the research repositories.

## Proofs

**C1 holds.** "Looking for AI Adversaries", first published 2025-11-06 19:42 UTC (platform timestamp), committed the same
day. Earlier working terms are dated too, but none of them names AI as an attacker.

| Term | First receipt | What it meant |
|---|---|---|
| Working with an AI coding agent | 2025-09-21 (commit) | Collaboration, not a threat category |
| "tribal clicking", "infinite monkeys" | 2025-10-14 (commit) | A way of working with the model |
| "AI adversaries" | 2025-11-06 (post) | First naming of AI-driven attack as a category |
| "context surfing" | 2026-09-13 (commit) | Our own analytic practice |
| "context leeching" | 2026-12-22 | Named after the disclosure; no pre-disclosure claim |

**C2 is met by one record, weakly.** Round 1 checked 14 candidate records and round 2 checked 25; one qualifies: on 2026-08-13, 54 days before
the disclosure, our daily GitHub hunt filed a public Android remote-access tool control panel whose code included a
chat-completion agent loop that runs commands on enrolled phones. The hunt flagged it as a remote-access tool, not for the
agent; no post, case or commit of ours ever mentioned the agent; and the code was checked only during this audit. It is
published tooling, not observed use.

**The measured negative is the strongest result.** Several million edge block and decision records stamped before the
disclosure, plus 1,567 AI-presence audits, show no agent-framework fingerprint. That agrees with three negatives we
published at the time (2025-11-06, 2026-08-21, 2026-11-25).

**C3 is not met.** The one C2 record came 1 hour 52 minutes after the repository was created: fast, but after the public
artifact. On ARTEX itself we ingested the vendor's indicators five days after the disclosure, and our post said "We did not
see this first."

**C4 is refuted.** Our own blog covered at least ten public reports of AI-agent attackers before the disclosure, including
one in February 2026 that described the same pattern seven and a half months earlier.

**Lead time.** One qualifying record; lead -0.08 days; median and range undefined at n = 1. Denominators: 14 candidates in round 1 (none qualified)
and 25 in round 2 (one qualified). A wider set of seven near-misses with public comparators ranged from -9 to +289 days (median +117), but every
positive gap came from addresses that others had flagged and a third party tied to AI tools months later. Later attribution
is not detection.

## Limits

- Absence in what we searched is not absence. C4 is refuted by our own coverage, not by a search of all prior work.
- Vendor primaries for the near-misses were read through our own posts, whose publish dates bound them.
- Certainty is capped at 95%. The C2 verdict carries 55% confidence.

## Conclusion, restated

We were looking early. We were not first. We know exactly how early and exactly how late because our records carry
clocks the instruments wrote at the time. Write the bet down before you look, send someone to break it, and keep what
survives. A lead claim without a timestamp is a story; with one, it is a measurement, even when the measurement says no.
