# Edge Decoys Feeding a Public Blocklist: A Dated Method Note

**Author:** Patrick Duggan, DugganUSA LLC (ORCID 0009-0001-0628-9963)
**Version:** 1.0
**Date:** 2026-12-14 (v1.0)
**License:** CC BY 4.0

## What it is

Decoys served from our own Cloudflare edge (a Worker in front of our domains). A visitor that acts on a decoy, rather
than merely requesting it, is recorded as a first-party observation and published to our threat feed at confidence 95,
above the default floor of the free IP list. The decoy paths and hostnames are kept private so they keep working.

Deception is not new: Thinkst's canarytokens have been freely available for years, and Tracebit has published
research on canaries against AI attackers since at least 2026-11-12. The contribution here is narrow: decoy trips on a
small operator's edge become blocklist entries that anyone can consume within the hour.

## Timeline (from our deploy ledger)

| Date (UTC) | Change |
|---|---|
| 2026-06-15 | First appliance-login canaries (cPanel/WHM/webmail) |
| 2026-10-30 14:48 | Canaries for scanners hunting AI coding-agent configuration files |
| 2026-12-07 17:51 | Private canaries with "earn the ban" (acting on a decoy, not looking at it) |
| 2026-12-07 18:00 | Decoy Microsoft sign-in hosts |
| 2026-12-12 23:49 | Five further decoys |

For comparison: Tracebit's study of frontier AI models diverted by game lures in an AWS range was published 2026-12-09.
The 2026-10-30 and 2026-12-07 entries predate it; the 2026-12-12 entry does not. Different instruments: theirs is an
in-account lure measured in a test range, ours an edge decoy observed on live traffic.

## What it measures, and what it does not

- Volume: about 76 to 92 published canary records a day on 2026-12-12 and 2026-12-13 (read from our `iocs` index,
  source edge-honeypot, 2026-12-14).
- It cannot tell a model from a person, and we make no claim about how many trips were AI agents.
- A published-range crawler or AI fetcher is excluded before publication; a self-declared crawler that cannot be
  verified is not.

## Availability

The feed is free with a registered key (analytics.dugganusa.com/stix/register); paid tiers and the Microsoft Defender
and Sentinel offer are listed at analytics.dugganusa.com/pricing.
