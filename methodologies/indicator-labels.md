# DugganUSA Indicator Labels: An Open Label Set for Threat-Intelligence Provenance

**Authors:** Patrick Duggan (DugganUSA LLC)
**Date:** December 13, 2026
**Version:** 1.1 (machine-readable: STIX 2.1 extension + JSON Schema). 1.0: the label set.
**Status:** Published specification
**License:** CC BY 4.0
**Canonical home:** https://docs.dugganusa.com/reference/indicator-labels/
**Schema:** https://docs.dugganusa.com/schemas/indicator-labels-1.1.json
**STIX extension:** `extension-definition--fcd19ca0-463f-48cd-850e-446e7431aa23`

## Abstract

Threat feeds usually reduce every indicator to one confidence number. Behind that number sit records of very different kinds: something the vendor observed itself, something copied from a public list, a range that happens to contain the address, and an address that appears only in proof-of-concept code. A defender cannot tell which they are trusting. This specification defines a small, closed label set that answers four questions for every indicator: where it came from (provenance), how exact the match is, whether blocking it costs anyone else anything (origin), and which of its dates means what. Every set includes an explicit "unknown" answer, so absence of knowledge is never read as a clean verdict. The labels are in production in the DugganUSA feed, its lookups, and the cases it writes into Microsoft Sentinel and Defender. We publish them openly so other feeds can use the same words.

## 1. Design principles

**P1. Small, closed vocabularies with an explicit "we don't know".** Each question has a handful of answers, and one of them always means "unknown". A growing share of unknown answers is a signal that the labeling is missing something, and is watched as such.

**P2. Never blend lanes.** Records from different provenance lanes are never merged into one score. When an indicator has records in several lanes, the strongest lane is reported (observed, then curated, then feed, then reference-only), and the others remain visible.

**P3. A range is not a detection.** Holding a CIDR block that contains an address is reported as block-coverage, never as a record of the address.

**P4. Two clocks.** The date a source published or observed an indicator and the date the record entered our index are different facts. The ingest date is never presented as a detection date.

**P5. Machines assert, people attest.** Automation writes labels and tags. Closing a case or changing a defender's posture is a human decision.

**P6. Append-only corrections.** Errors are corrected with dated notes beside the original, and withdrawn indicators are re-published as revoked (STIX 2.1, same identifier, `revoked: true`) rather than silently deleted.

**P7. Credit stays attached.** Every redistributed or referenced record names its source. A third party's work is never relabeled as our observation.

**P8. Nothing is 100%.** Confidence is capped at 95.

## 2. The label set

### 2.1 Provenance: where did it come from?

| Label | Meaning |
|---|---|
| `observed` | Seen by DugganUSA sensors (edge traps, own scanning). |
| `curated` | DugganUSA research: an analyst read the primary source and entered the record. |
| `feed` | A public list we redistribute, named at its source. |
| `reference-only` | Named in public proof-of-concept code or vendor research. A reference, not a detection. |
| `block-coverage` | A range we carry covers it; no exact record is held. |
| `adjacent-only` | Not held, but its /24 network or registrable domain is. |
| `not-held` | No record. Not the same as clean. |
| `unknown` | The lookup failed or was incomplete. Never clean. |

### 2.2 Exactness

An exact match means the address, domain, URL or hash itself is held. A range match means a CIDR block containing it is held (P3).

### 2.3 Origin: does blocking it hurt anyone else?

| Value | Meaning | Defender action |
|---|---|---|
| `actor-infra` | A host the operator rented or compromised and controls. | Block. |
| `shared-egress` | A doorway many unrelated people share: consumer VPN exits, mobile carrier NAT, Tor exits, Cloudflare WARP. | Do not block; the cost falls on everyone behind it while the operator moves on. |
| `unclassified` | A real network we decline to guess about. | Treat as unknown. |
| `unknown` | The network could not be resolved. | Not a verdict. |

### 2.4 The two clocks

- **Source date:** when the finder published the indicator, or when our own sensor observed it.
- **Ingest date:** when the record entered our index.

An early-sighting claim requires either a first-party (`observed`) record whose timestamp precedes the comparator, or corroboration by parties unrelated to the comparator with earlier dates (P4).

## 3. Implementation status

In production as of 2026-12-13: the provenance legend in every Sentinel/Defender case our playbooks write; exact and range results and provenance basis in the lookup APIs; the origin column on CSV feed pulls with `?origin=1`; confidence capped at 95 on the TAXII collection; revocation through TAXII. Interface details are on the canonical page.

### 3.1 Version 1.1: the labels on the wire

Version 1.1 makes the set machine-readable. Each indicator in the TAXII collection carries a STIX 2.1 property extension: `provenance`, `match`, `origin` (addresses only), `source`, `source_date` (when the record carries it) and `ingest_date`. The collection serves the matching `extension-definition`. A plain label, `dusa-provenance:<lane>`, rides alongside it. The CSV lanes take `?labels=1` for a `provenance` column. Every surface reads one lane decision, so the lookup, the feed and the case notes cannot disagree.

Two design choices came from measurement, not preference:

1. **Extension plus tag, not custom properties.** In our own Microsoft Sentinel workspace on 2026-12-13, the ThreatIntelIndicators import kept a STIX object's `extensions` (Microsoft's own indicators carry one) and dropped every custom `x_` property. None of ours survived. The tag is the fallback for any consumer that drops extensions as well.
2. **No forced re-import.** A new field would otherwise change the version of 118K indicators and bill every customer's ingestion for it. The labels are excluded from the material fingerprint that decides `modified`, so they reach a client with the indicator's next real change. Until then a hunting query reads the indicator as `unlabelled`: unknown, never clean.

**Validation.** A collection page produced by the production code, with one indicator in each lane, passes the OASIS STIX 2.1 validator (`stix2-validator` 3.2.0) in `--strict` mode. Getting there meant declaring our older `x_dugganusa_*` properties through a second, `toplevel-property-extension` definition instead of leaving them as bare custom properties, which STIX 2.1 discourages. The extension-definition's schema reference carries the file's SHA-256, and schema versions are immutable.

The public Sentinel and Defender content (hunting queries, analytic rules, Defender custom detections) returns `Provenance` and `Origin` columns, with two settings (`lanes`, `skip_shared_egress`). Nothing is filtered by default.

## 4. Lineage and acknowledgement

The primitives are precedented. Provenance follows the W3C PROV distinction between generation and attribution; the indicator format and revocation semantics are STIX 2.1. "Exact versus range" and "origin" came from errors we made and corrected in public. The way this specification is published (versioned, append-only, openly licensed, citable) follows the Weft Schema by Cleansheet (https://weftgraph.org), which did the same for healthcare.

## 5. Versioning

Append-only: labels may be added or marked deprecated, never silently removed or redefined.

## How to cite

> Duggan, P. *DugganUSA Indicator Labels, version 1.1.* DugganUSA LLC, 2026. In: DugganUSA Threat Intelligence Research, https://doi.org/10.5281/zenodo.17810099
