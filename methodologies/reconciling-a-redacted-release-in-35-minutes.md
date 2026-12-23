# Reconciling a Partly Redacted Government Release in 35 Minutes: Inventory, Redaction Census, Referenced-but-Absent Documents and a Negative Control, Applied to the DOJ Epstein Co-Conspirator Records

**Author:** Patrick Duggan
**ORCID:** [0009-0001-0628-9963](https://orcid.org/0009-0001-0628-9963)
**Affiliation:** DugganUSA LLC, Minnesota (independent researcher)
**Research assistance:** Butterbot (DugganUSA's AI system) and Claude (Anthropic)
**Date:** December 23, 2026
**Version:** 1.0 (December 23, 2026: first publication)
**Companion:** [Measuring Revisions to a Government Document Release](./measuring-revisions-to-a-government-document-release.md) (v1.2, December 12, 2026)
**License:** CC BY 4.0

---

## Abstract

A member of Congress said on national television on December 23, 2026 that the Justice Department's redactions of Epstein co-conspirator records amounted to a "massive cover-up." We asked what a public, already-indexed copy of the release could say about that claim within one working session. Starting from a full-text index of 403,093 documents from the DOJ release, we identified 111 records about the co-conspirator investigation and the prosecution memos in 41 seconds, downloaded the DOJ's current copy of the 106 DOJ files in 8 minutes 41 seconds, and measured every page in 16 minutes 27 seconds: about 35 minutes from first query to findings. All 106 files are still published (21 moved between data sets). 100 carry redaction bars, 10,308 bars across 2,305 pages. Six changed after January 30, 2026. Words remain readable under a bar in 12 records (48 words), which we withhold under a victim-protection rule. The most useful result came from the documents' own metadata: the released cover emails name the prosecutors' internal memos by file name and date, including a December 19, 2019 "memo re co-conspirators", and none of the named memos was found in the index. A tempting method failed: text comparison between copies produced thousands of candidate "filled blanks", and a negative control (files the DOJ never changed) showed most of them were scanning noise, 1.17 candidates per page in unchanged files against 2.49 in changed ones. We publish the method, the control, the failure, the effort ledger for building the index (124 of 4,506 commits, 72 of 339 active days since October 2025) and the limits.

**Keywords:** document analysis, redaction, government transparency, negative control, information retrieval, Meilisearch, data journalism, reproducibility

---

## 1. Question

Rep. Madeleine Dean said she had visited the DOJ's Epstein reading room five times and that records concerning potential co-conspirators remained redacted. Members of Congress can see unredacted copies; the public cannot. So the public question is not "what is under the bars" but:

1. What does the public release contain about the co-conspirator investigation?
2. How heavily is it redacted, and has that changed since the January release?
3. Does the release itself point to records that are not in it?
4. How fast can an existing index answer 1 to 3, and what did that index cost to build?

We did not try to infer what any redaction hides (section 7).

## 2. Materials

- **Index.** `epstein_files`, a Meilisearch index of OCR text from the DOJ Epstein release plus related court records: 403,093 documents on December 23, 2026 (live count at `analytics.dugganusa.com/api/v1/search/stats`). The wider platform held 34.18M documents across 89 indexes that day, including the ICIJ offshore-leaks data (2,016,524 entities, 3,339,267 relationships). It runs on one virtual machine with Meilisearch Community Edition; the build is described in the companion paper and in our blog.
- **Dated copy.** Our January 30, 2026 download of the release, whose OCR text is what the index holds.
- **Current copy.** The DOJ's files at justice.gov/epstein, downloaded December 23, 2026 with a declared research user agent and a three-second pause between requests.
- **Tools.** PyMuPDF for page rendering and text layers; our redaction scanner (`doj-redaction-scan.py`, pixel-verified bar and under-bar detection, method adapted from rhowardstone/Epstein-research-data); Python difflib; SciPy connected components for bar counting.

## 3. Method

1. **Inventory.** Ten exact-phrase queries against the index ("investigation of co-conspirators", "co-conspirator investigation", "potential co-conspirators", "other co-conspirators", "Payments to Potential Co-Conspirators", "target letter", "pros memo", "prosecution memo", "subject of the investigation"), up to 60 results each, deduplicated on EFTA number. Result: 111 records, 106 of them DOJ files (5 court-record or other sources).
2. **Current state.** For each DOJ file, request the PDF under its recorded data set, then under all twelve data-set paths before calling it removed (the trap documented in the companion paper: a 404 under one path is not a removal).
3. **Redaction census.** Render each page at 100 dpi in greyscale; count solid dark connected components at least 20 by 6 pixels with fill ratio above 0.7 ("bars").
4. **Readable under the bar.** A text-layer word counts as under a bar when at least 75% of its box renders near-black in all channels. Recovered words go only to an owner-only file (mode 0600) outside any repository; this paper reports counts and regex categories.
5. **Referenced-but-absent documents.** Extract attachment file names ("Attachments:" lines) and memo references (bulleted lists) from the released emails. For each named memo, search the index for text that would appear inside the memo itself, and record whether only cover emails return.
6. **Fill attempts, with a negative control.** (a) Sibling copies: records released more than once were paired by Jaccard similarity of five-word shingles (threshold 0.35); token runs present in one copy and absent at the aligned position in the other were counted as candidate fills. (b) Version delta: token runs in our January text absent from the DOJ's current text layer. The control: files whose DOJ Last-Modified date precedes January 31, 2026, which by construction cannot contain DOJ edits after our copy.
7. **Effort ledger.** All commits since October 1, 2025 in our platform repository, classified as Epstein work when the subject or any touched path matches epstein, doj, efta, icij, redact or maxwell.

## 4. Results

### 4.1 Timing (UTC, December 23, 2026, from file timestamps)

| Step | Time |
|---|---|
| Inventory: 111 records from the index | 41 s |
| Download 106 current DOJ files (3 s courtesy delay) | 8 min 41 s |
| Render and measure 2,305 pages, plus index lookups | 16 min 27 s |
| Named-memo presence checks and sibling comparison | about 1 min |
| **First query to findings** | **about 35 min** |

The index answers questions in seconds; the time goes to politeness and rendering.

### 4.2 State and redaction

| Measure | Value |
|---|---|
| DOJ files still published | 106 of 106 (86 under the recorded data set, 20 moved, 18 of them to Data Set 8) |
| Files with at least one bar | 100 of 106 |
| Bars | 10,308 on 2,305 pages |
| Changed after January 30, 2026 (DOJ Last-Modified) | 6 of 106: Feb 19 (2), Mar 3, Mar 30, Apr 3, Jul 16 |
| Records with words readable under a bar | 12 (48 words; categories: 33 "other", 1 number or date, 1 name-shaped) |

Heaviest bar density (two pages or more): the March 24, 2021 Maxwell superseding-indictment email thread (EFTA00020335, EFTA00019484, EFTA00020331, EFTA00020333: 41 to 57 bars per page) and the two copies of the co-conspirator status email (EFTA00027947, 88 bars; EFTA00030689, 64 bars). Largest absolute counts: EFTA02857863 (4,944 bars, 582 pages) and EFTA02731082 (1,911 bars, 86 pages).

### 4.3 Documents the release names but does not contain

The released Southern District of New York emails name these internal documents. For each, a search for text from the document itself returned only cover emails.

| Named document | Date | Cover emails |
|---|---|---|
| Epstein status memo to ODAG | 2019-03-05/06 | EFTA00031319, EFTA00019481 |
| Epstein prosecution memo | 2019-06-17 | EFTA00024399, EFTA00028535, EFTA00031508 |
| Epstein status memo for ODAG | 2019-06-19 | EFTA00010709 |
| Epstein urgent matter report | 2019-06-24 | EFTA00040737, EFTA00024399 |
| Memo re co-conspirators ("a December 2019 update memo on the status of our co-conspirator investigation") | 2019-12-19 | EFTA00021904 |
| Maxwell prosecution memo, drafts | 2020-03-10 to 2020-04-15 | EFTA00009935, EFTA00025546, EFTA00027823, EFTA00011362, EFTA00019434, EFTA00030003, EFTA00019244, EFTA00022084, EFTA00019235 |
| Supplement evaluating perjury counts | undated | EFTA00021904 |
| Maxwell superseder prosecution memo and S2 indictment drafts | 2021-03-24 | EFTA00019484, EFTA00020331, EFTA00020333, EFTA00020335 |
| MCC prosecution memo | undated | EFTA00015359, EFTA00030956 |
| Third supplement to the 2008 prosecution memo | 2008-02-13, corrected 2008-06-27 | EFTA00013908 |

This is a finding about the release, not about intent. Internal prosecution memos are routinely withheld as deliberative, and the release quotes that exemption repeatedly (for example EFTA00024032).

### 4.4 The fill attempt and its control

| Method | Candidates | Control result |
|---|---|---|
| Sibling copies (32 pairs) | 4,164 in 34 records | not separable from OCR variation between copies |
| January text vs current text | 3,793 in 78 records | unchanged files: 1.17 per page (1,720 on 1,474 pages); changed files: 2.49 per page (2,073 on 831 pages) |
| Name-shaped candidates, version delta | 442 | 0.172 per page unchanged vs 0.226 changed |

Files that cannot contain edits produce about half the candidate rate of files that do. Most candidates are therefore two OCR passes reading the same page differently, not text the DOJ removed. We report no filled blanks from text comparison. Real fills require an image-level comparison (bar present in one copy, ink in the other at the same position), which the companion paper's `diff` mode performs and which we did not run for this paper.

### 4.5 Effort ledger: what the index cost to build

| Window | All commits | Epstein commits | Active days, all | Active days with Epstein work |
|---|---|---|---|---|
| 2025-10-01 to 2026-12-23 | 4,506 | 124 (2.8%) | 339 | 72 (21%) |
| From first Epstein commit (2026-02-09) | 3,493 | 124 (3.5%) | | |

Epstein work came in bursts: February to April 2026 (62 commits, the build), October 2026 (28) and December 2026 (16). Commits are a proxy for effort, not hours. They understate work done on the search VM outside the repository and overstate trivial commits. With that caveat, the index cost a few percent of engineering commits and touched about one working day in five, mostly in short bursts, while the threat-intelligence product took the rest.

## 5. Discussion

**The release documents its own gaps.** The most useful result needed no image analysis. Prosecutors' emails carry attachment names with dates, so the release lists records it does not contain. That turns an unanswerable public question ("what is hidden?") into a specific request ("produce the 2019-12-19 memo re co-conspirators") that anyone with reading-room access can make.

**Redaction density is a map, not a verdict.** Bars concentrate in prosecutor email threads, where most probably cover staff names. Density says where to look, not what is there.

**The cover-up claim, narrowly.** In this slice, 100 of 106 files are unchanged since January. We see no wave of post-release redaction. Whether the original redactions were too broad cannot be answered from public copies.

**Negative controls make document science honest.** Without the unchanged-file control, the fill attempt would have produced a headline number in the thousands. The control took minutes and reversed the conclusion.

**An index is a standing instrument.** Most of the 35 minutes went to courtesy delays and rendering. The investment that made it fast was made ten months earlier, at a cost of a few percent of commits.

## 6. Limitations

- "Not found" means not found in the 403,093 documents we index, which do not cover every file the DOJ has published.
- The inventory depends on query wording; records about co-conspirators that never use the queried phrases are missed.
- Bar counts include non-redaction dark shapes (logos, table rules) above the size threshold; we did not hand-validate a sample.
- Sibling pairing at Jaccard 0.35 may pair quoted threads that are not true copies.
- The effort ledger counts commits, not hours, and only in one repository.
- We relied on a summary of the congresswoman's interview, not the full broadcast.

## 7. Ethics

We did not attempt to infer redacted text, and we advise readers not to ask AI systems to do so: a confident guess is often wrong, and a correct one can expose a victim the redaction protects. Words found readable under bars are held in an owner-only file and are not published. Image regions are counted, never described (companion paper, section on forensic distance). EFTA numbers are published so every claim can be checked against the public release.

## 8. Reproducibility

The query list, thresholds and counts are in this paper. The redaction scanner is `scripts/doj-redaction-scan.py` in the DugganUSA platform repository. The public search over the release is free at epstein.dugganusa.com. A copy-paste research toolkit (search terms, AI prompts that forbid guessing, a graph method) is at dugganusa.com/post/epstein-files-search-terms-ai-prompts-toolkit.

## References

- Dean, M. Interview, MSNBC Morning Joe, as summarized by mblip, "'MASSIVE COVER-UP!': Rep. Dean on Epstein files redactions" (undated page, read December 23, 2026).
- U.S. Department of Justice, Epstein library, justice.gov/epstein (current copies downloaded December 23, 2026).
- Duggan, P. Measuring Revisions to a Government Document Release, v1.2, DugganUSA Research, December 12, 2026.
- rhowardstone, Epstein-research-data, defective-redactions technical report (method for pixel-verified under-bar detection).
- DugganUSA, "MEMO-RY HOLE" reading-room guide and research toolkit, dugganusa.com, December 23, 2026.
