# Measuring Revisions to a Government Document Release: Restoration, Re-redaction and Provenance in the DOJ Epstein Files, January to December 2026

**Author:** Patrick Duggan
**ORCID:** [0009-0001-0628-9963](https://orcid.org/0009-0001-0628-9963)
**Affiliation:** DugganUSA LLC, Minnesota (independent researcher)
**Research assistance:** Butterbot (DugganUSA's AI system) and Claude (Anthropic)
**Date:** December 12, 2026
**Version:** 1.2 (December 12, 2026: section 5 on the release in court, Appendices A and B, archive manifest fingerprint; section 4.4 counts corrected to 8 image-level, 8 re-scan, 4 readable)
**Previous:** 1.1 adds the tip-intake census and the duplicate-log finding and corrects the revealed-name count from three to two
**License:** CC BY 4.0

---

## Abstract

Government document releases are not fixed objects. Files are withdrawn, restored, moved and re-redacted after publication, usually without notice, and a reader who sees only the current site cannot tell what changed. We describe a low-cost method for measuring such revisions from a dated local copy, using HTTP header comparison, cross-folder resolution, same-extractor text comparison and third-party web archives, and we apply it to the U.S. Department of Justice's Epstein files release against a copy taken on January 30, 2026. Of 521 files we hold from the datasets the DOJ withdrew in February 2026, all 521 were served again in December (0 missing). 20 of the 521 (3.8%; 95% Wilson interval 2.5% to 5.9%) differ in size from our copy, against a background rate of 11 changes in 1,439 randomly sampled files from the full release (0.76%; 0.43% to 1.36%). Changes arrived in dated batches between February 19 and May 21, 2026. Where the change is readable as text, every removal we observed is a personal identifier (telephone numbers, an email address, a date of birth, surnames, tipsters' towns and ZIP codes, and the names of private individuals accused in unverified tips), and several files had previously blacked-out text revealed, including parts of tip allegations. We found no text removed for its subject matter. FBI tip intakes were revised most heavily: 25 of the 30 we had classified changed after January 30, 24 of them on March 16, 2026. Two copies of the same FBI case log now disagree, one revealing two names the other still redacts. In court, the DOJ told the judge in *United States v. Maxwell* that flagged documents would be re-posted "ideally within 24 to 36 hours" under their original Bates numbers; the numbers persisted, but the dated re-posts we measured came weeks to months later. Of the 979 release pages cited in Maxwell's own filings, the 173 we can match to our copy include none in a file the DOJ changed in substance. Naive comparison against our own search index overstated the changes: four files appeared to double in length and two appeared to lose readable passages, and all six effects disappeared when both versions were extracted with the same tool. We report the method, results, the artifacts that nearly produced false findings, and the ethical constraints under which the work was done.

**Keywords:** document provenance, government transparency, web archiving, redaction, change detection, data journalism, reproducibility

---

## 1. Introduction

In December 2025 and January 2026 the DOJ published several hundred thousand files relating to Jeffrey Epstein, numbered in an EFTA series and grouped into twelve "Data Sets". In February 2026 many files became unavailable, and reporting described large-scale removals. We had downloaded the release on January 30, 2026 and indexed its text for public search.

That copy makes three questions answerable that the live site cannot answer by itself:

1. Which withdrawn files have come back?
2. Which files changed after January 30, and when?
3. When a file changed, what kind of material changed?

This is independent, analytical work by an educated amateur, not an institution. Its strength is the corpus: a copy of the release preserved from January 30, 2026 and maintained since, indexed, hashed and checked file by file, which few others hold. Its method is chosen so that anyone with a dated copy can repeat it.

The questions matter beyond this release. Any document collection published on the web can be revised in place. A dated copy plus the method below turns "the site looks different" into dated, per-file measurements.

## 2. Data

| Item | Value |
|---|---|
| Reference copy | DOJ Epstein files release as downloaded January 30, 2026 |
| Search index | about 403,000 documents (DOJ datasets plus related court records), Meilisearch |
| Identifier list for sampling | 322,396 EFTA identifiers from our holdings |
| Live source | `https://www.justice.gov/epstein/files/DataSet N/EFTAxxxxxxxx.pdf` |
| Second witness | Internet Archive Wayback Machine (CDX API and raw captures) |
| Measurement dates | December 11 and 12, 2026 |

Two populations are analysed:

- **Withdrawn-set population (W):** every file we hold from Data Sets 3, 4, 5, 6, 7 and 12, the sets our February 2026 reporting found almost entirely delisted. n = 521. Census, not a sample.
- **Background population (R):** a uniformly shuffled sweep over all 322,396 identifiers, in progress at a rate of one request every three seconds. At the time of writing 1,527 files had been checked, 1,439 of them with full header metadata (the first 88 rows predate the metadata fields).

## 3. Method

### 3.1 Header comparison

For each file we send an HTTP HEAD request and record status, `Content-Length`, `Last-Modified` and `ETag`. A file is **changed** if its served size differs from our copy, and **changed after the reference date** if `Last-Modified` is later than January 30, 2026. One file in W carries a post-reference date with an identical size; we count it as dated-changed but not size-changed.

### 3.2 Cross-folder resolution

A 404 at the expected address is not treated as removal. The file is requested under all twelve dataset folders, and only a file absent from all twelve is classed **removed**. This rule was adopted after an early sample in which 67 of a dataset's files returned 404: all 67 were present elsewhere (63 in Data Set 8, 3 in Data Set 10, 1 in Data Set 3), because our archive had filed them under the wrong dataset. A run of photographs initially classed as removed from Data Set 2 had been moved to Data Set 3.

### 3.3 Same-extractor text comparison

For changed files that carry text, the current DOJ file is downloaded and its text extracted with `pdftotext -layout`. The reference copy's PDF is extracted with the same tool, and the two texts are compared by letter count, line diff and per-token count differences. Downloads are deleted immediately after extraction. Comparison is done on the host that stores the reference copy, so no reference files are moved.

### 3.4 Classification

Each readable change is classed by the kind of material removed or added (contact detail, date of birth, name, location, other), and by direction (removed or revealed). Photographic content is not examined (section 8), so image-only changes are recorded as "image-level, not examined".

### 3.5 Second witness

The Wayback CDX API gives capture dates and status codes for addresses we did not monitor ourselves. It dates the withdrawal of the per-dataset bulk zip files.

### 3.6 Request conduct

Requests identify the client by a named user agent with a contact URL, are spaced three seconds apart, stop on HTTP 429, and do not circumvent access controls. The DOJ's paginated listing pages refuse automated requests beyond the first page. We did not work around this. Files were requested directly by identifier from our own holdings.

## 4. Results

### 4.1 Restoration

All 521 files in W are served in December 2026. None is removed.

| Data Set | Files held | Served | Size changed | Last-Modified after Jan 30 |
|---|---|---|---|---|
| 3 | 67 | 67 | 8 | 9 |
| 4 | 152 | 152 | 1 | 1 |
| 5 | 120 | 120 | 2 | 2 |
| 6 | 13 | 13 | 1 | 1 |
| 7 | 17 | 17 | 0 | 0 |
| 12 | 152 | 152 | 8 | 8 |
| **Total** | **521** | **521** | **20** | **21** |

In R, 1,516 of 1,527 files were served at their expected address and 11 under a different dataset folder. None was removed.

### 4.2 Change rate

| Population | n (dated) | Changed after Jan 30 | Rate | 95% Wilson interval |
|---|---|---|---|---|
| W (withdrawn sets, size-changed) | 521 | 20 | 3.8% | 2.5% to 5.9% |
| R (random background, dated) | 1,439 | 11 | 0.76% | 0.43% to 1.36% |

The intervals do not overlap. Within W the changes concentrate further: Data Sets 3 and 12 hold 16 of the 20 (16 of 219, 7.3%), while Data Sets 4 to 7 hold 4 of 302 (1.3%).

### 4.3 Timing

`Last-Modified` dates on changed files cluster on a few days: February 19 (both populations), February 24 (seven Data Set 3 files in one day), February 27, March 3 to 7, March 16, March 24, March 30 and May 21. A batch pattern is consistent with a review queue processed in groups. It does not by itself establish the reason for any change.

In R, the monthly distribution of `Last-Modified` is: December 2025, 70; January 2026, 1,358; February 2026, 8; March 2026, 2; May 2026, 1.

### 4.4 What changed

Of the 20 changed files in W (per-file list in Appendix A):

| Kind of change | Files |
|---|---|
| Image-level only (photograph contact sheets and photographs); text identical within ±3% or no text layer | 8 |
| Re-scan or re-OCR; no material text difference under same-extractor comparison | 8 |
| Readable text change | 4 in W, plus 2 tip-intake records outside W |

Readable text changes, across both populations:

| Material | Direction | Files |
|---|---|---|
| Telephone numbers and account identifiers in a subpoena log | removed | 1 |
| A personal email address in the same log | removed | 1 (same file) |
| A witness's birth year and the year she turned 14, in a grand jury transcript | removed | 1 |
| A surname left visible in one line of an FBI report on prospective defense witnesses | removed | 1 |
| A tipster's town and ZIP code, in two FBI intake records of the same tip | removed | 2 |
| Two names in the subpoena log | revealed | 1 (same file as above) |
| A state name in a prosecution memo | revealed | 1 |

Every readable removal is a personal identifier. No readable removal concerned the subject matter of a document. In two files the revision went the other way: text that had been blacked out is now visible.

### 4.5 FBI tip intakes

We classified 30 tip-intake records (an FBI employee's record of a public tip, unverified by definition). Their current DOJ status:

| Result | Files |
|---|---|
| Changed on March 16, 2026 | 24 |
| Changed on March 5, 2026 | 1 |
| Unchanged since the original release | 5 |

25 of 30 (83%) against 0.76% for the background population. Same-extractor comparison of the 25:

| Material | Direction | Tips |
|---|---|---|
| Tipster town, ZIP code or employer | removed | 12 |
| Names of private individuals accused in the tip | removed | 2 (one inconsistently: a second accused person in the same tip remains named) |
| Passages of the allegation, browser details | revealed | 5 |
| Re-scan only, no material difference | | remainder |

No public figure's name was removed from any tip: where a tip naming a public figure changed, the name is present in both versions. One tip containing a self-identified victim's own location was not changed by the DOJ.

### 4.6 Two copies of one log

The release contains two copies of the same FBI case log (EFTA02730741 and EFTA02730486). The first, revised in early March, now shows two names in entries dated August 2, 2019; the second, unchanged since January 31, shows the same entries as redacted. Both names appear unredacted elsewhere in the release, so the revision removed an over-redaction without updating the duplicate. The same revision removed telephone numbers and a personal email address from the first copy.

### 4.7 Bulk downloads

The DOJ formerly offered each Data Set as a single zip file. Wayback captures show the Data Set 9, 10 and 11 zips responding normally and then returning 404 from February 13, 2026. As of December 2026 the zips are not served. Individual files are.

## 5. The release in court

The DOJ described its correction process to the court in letters filed on the public docket of *United States v. Maxwell*, 20 Cr. 330 (S.D.N.Y.), entries 847, 848 and 850 (January 31 to February 5, 2026), the February letters signed by the Attorney General, the Deputy Attorney General and the U.S. Attorney for the Southern District of New York. They state that a document flagged by a victim "promptly will be pulled down" and re-posted in redacted form "ideally within 24 to 36 hours," using "the same Bates number the document previously bore"; that "several thousands of documents and media" had been taken down by February 2, including about 9,500 covered by the Maxwell protective orders; that about 7,000 were flagged over first names, nicknames, misspellings or initials; that the zipped datasets were removed "to permit for prompt redactions"; and that the search index had to be re-built so metadata would be cleansed. The letters answered a February 1 letter from victims' counsel docketed as entry 849.

### 5.1 Representation against measurement

| DOJ statement | Our measurement |
|---|---|
| Same Bates number on re-posting | Consistent: every changed or restored file kept its EFTA identifier |
| Scope: victim-identifying information | Consistent for readable removals in W; the March 16 tip pass (section 4.5) also removed tipsters' locations and accused private individuals' names, which the letters do not describe |
| Re-posting "ideally within 24 to 36 hours" | Earliest dated change February 19, then batches to March 30 and one file on May 21 (section 4.3). `Last-Modified` records the latest upload, so a faster first re-post followed by a later revision cannot be excluded |
| Bulk zips removed, to be re-posted | Data Set 9, 10 and 11 zips return 404 from February 13; not served as of December 2026 (section 4.7) |

### 5.2 The defendant's citations

Maxwell's petition to vacate her conviction was amended on the basis of the release (Dkt. 853, 857), denied on August 24, 2026 (Dkt. 869), and is the subject of a pending motion to alter the judgment (reply filed December 10, Dkt. 878). Her filings cite 979 distinct EFTA page numbers. We mapped each to a document in our reference copy using validated page ranges and, where ranges were unreliable, a search for the page's printed stamp:

| Cited pages | Pages | Documents |
|---|---|---|
| In files unchanged since January 30 | 120 | about 64 |
| In files withdrawn and restored byte-identical | 15 | 6 |
| In files changed after January 30 | 38 | 2 |
| Not in our reference copy | 806 | not mapped |

Both changed files differ only by re-scan noise under same-extractor comparison. For every citation we can check, the cited document reads the same in our January copy as in the current release. One of the two is an internal prosecution memorandum marked attorney work product and grand jury material, which the defendant filed as an exhibit; she cites pages 82 to 167 of its numbering, of which our copy holds 82 to 118.

### 5.3 A worked cross-check

Holding the memorandum, the trial transcript and the court's opinion in one index allowed one argument to be checked against all three. On the date of the household rules at Epstein's Palm Beach residence: the memorandum's summary of the house manager's 2019 interview places Maxwell's management of the residences from about 1993 and an instruction to staff not to make eye contact with Epstein at about 2000; the trial transcript has him describing the rules as mostly oral and the written booklet as given in "2001, maybe 2002"; the opinion relies on the rules, the manual and the eye-contact instruction together. The citations are accurate as far as our copy shows, and the three records agree more than the argument suggests. We report the comparison, not its legal weight, which was the court's to decide.

## 6. Artifacts that nearly produced false findings

Three artifacts each produced a plausible but wrong result before being caught. We report them because a less cautious analysis would have published them.

1. **Wrong-folder 404s** (section 3.2): a three-in-four "removal" rate in one dataset was entirely our own filing error.
2. **Index-versus-PDF comparison:** comparing the DOJ's current PDF text with the text in our search index made four files appear to roughly double in length (+90% to +176% letters) and two appear to lose readable passages (−23% and −31% letters, one with its dictionary-word rate falling from 0.89 to 0.39). With both versions extracted by the same tool, all six differences fell to within 2.5%. Our index holds a different, and in places partial or better, OCR of the same pages. Comparisons must hold the extractor constant.
3. **OCR noise:** re-extraction of a scanned page varies by character. A 2002 invoice "changed" only through recognition differences. Token-level differences need a count threshold and human reading before being called edits.

A fourth limitation is structural rather than an artifact: a redaction drawn over a photograph changes the file but not its text, so text comparison cannot see it.

## 7. Limitations

- Release v2.9.0 of this repository was archived twice on Zenodo. Record 10.5281/zenodo.25110622 is a mistaken duplicate that does not contain this paper; 10.5281/zenodo.25110629 is version 1.0.
- Version 1.1 reported 7 image-level and 5 readable changes in W. Re-checking each file's same-extractor result showed 8 and 4; corrected in 1.2.
- 806 of the 979 release pages cited in the Maxwell filings (section 5) are not in our reference copy, 742 of them in one band of Data Set 9 (EFTA00170000 to EFTA00229999). The DOJ's listing pages refuse automated paging (section 3.6), so the band will be filled from the re-posted bulk files or a public mirror, not by paging.
- The DOJ stated in the survivors' class action that 0.1% of released pages held unredacted victim information. We do not count victim identifiers (section 8), so we can neither confirm nor refute that figure.
- R is still in progress. Its rate will be updated as the sweep completes (about eleven days at the polite request rate).
- Size and `Last-Modified` detect change, not reason. We report what changed and when, not why.
- Eight of the 20 W changes are image-level and were deliberately not examined, so the classification in 4.4 covers text only.
- Our reference copy is itself a sample of the release as of one date. Files published after January 30 or never captured by us are outside scope.
- Server headers can be reset by migrations or re-uploads that change no content. Same-extractor comparison guards against reading such events as edits.

## 8. Ethics

The release contains material concerning victims of sexual abuse, some of them minors at the time. The work was bound by the following rules, set before measurement:

- **Forensic distance.** Photographs the DOJ removed or withheld are never opened, copied, described or published. They are identified by number, size and SHA-256 only. Image-only changes were therefore recorded and not examined.
- **Victim identifiers stay out of public search.** Where a record identifies a victim, the identifying detail is withheld in our public index and the original kept in a private archive.
- **Later DOJ redactions are applied to our copy.** When the DOJ removed a personal identifier after January 30, we applied the same removal to our public index (31 documents across 16 files, verified by read-back), keeping the original privately.
- **Our own error.** In February 2026 we published a downloadable archive of documents we believed removed. Under this method, five of its files turned out to be versions the DOJ later re-redacted, including one photograph. We withdrew the archive on December 12, 2026 and said so on the pages that linked it.
- **No identifiers in this paper.** No removed identifier is reproduced here. A word-frequency figure of removed text was considered and rejected because it would republish the material removed.

## 9. Reproducibility

The method needs a dated copy, an HTTP client, a PDF text extractor and a diff tool. Our implementation:

| Step | Implementation |
|---|---|
| Background sweep with header metadata and twelve-folder resolution | `scripts/epstein/doj-sweep.py` |
| Write DOJ status and dates back to index records | `scripts/epstein/doj-status-update.py` |
| Same-extractor comparison | `pdftotext -layout`, Python `difflib` |
| Integrity of the reference copy | SHA-256 manifest of the full archive, completed December 12, 2026: 237,719 files, manifest file 26,444,900 bytes, SHA-256 `d50d901e0c567f45c80b57c852d0dbdf02832fa5193a5ab1d192ffab28b8cd29`; plus a storage snapshot of the same date |

Per-file results for the changed files in W and the tip intakes are in Appendix A; R's per-file table will follow when the sweep completes. Publishing the manifest's own hash in this archived paper fixes, with a third-party timestamp, the state of our copy on December 12, 2026: anyone given the copy can re-hash it and compare. Text diffs are not published, for the reasons in section 8.

Each search result on the public index now carries the provenance this method produces: source, DOJ status, the date of any DOJ change after January 30, the date checked, and a link to the DOJ's own copy.

## 10. Conclusion

The February 2026 withdrawals were not permanent. Every withdrawn file we hold is back. The release was nevertheless revised after publication: files in the withdrawn sets changed at about five times the background rate, in dated batches, and every readable removal was a personal identifier. The finding is consistent with a privacy review that corrected missed redactions and, in at least two places, over-redactions. It is not evidence of removal by subject matter, which we looked for and did not find in readable text.

The broader result is methodological. A dated copy, polite header requests and a constant extractor are enough to measure how a public record changes, and each step has a failure mode that produces a confident wrong answer if skipped. The same copy made a second kind of question answerable: whether statements about the release, made to a court, match what was measured, and whether a litigant's citations rest on documents that later changed.

---

*95% confidence cap. Figures as of December 12, 2026; the background sweep continues and this paper will be versioned as it completes.*

---

## Appendix A. Changed files

### A.1 Withdrawn-set population (W): the 20 size-changed files

| File | Data Set | Last-Modified | Bytes, Jan 30 copy | Bytes, December | Category |
|---|---|---|---|---|---|
| EFTA00004248 | 3 | 2026-02-24 | 548,465 | 384,908 | image-level |
| EFTA00004448 | 3 | 2026-03-03 | 12,283,621 | 12,282,726 | image-level |
| EFTA00004477 | 3 | 2026-02-24 | 44,763,751 | 44,762,840 | image-level |
| EFTA00004577 | 3 | 2026-02-24 | 38,574,545 | 38,574,580 | image-level |
| EFTA00004800 | 3 | 2026-02-24 | 42,433,819 | 42,424,895 | image-level |
| EFTA00004898 | 3 | 2026-02-24 | 31,820,555 | 31,815,295 | image-level |
| EFTA00005091 | 3 | 2026-02-24 | 42,712,798 | 42,601,905 | image-level |
| EFTA00005386 | 3 | 2026-02-24 | 34,765,089 | 34,350,996 | image-level |
| EFTA00007157 | 4 | 2026-03-03 | 19,449,060 | 19,448,857 | re-scan / OCR noise, no material difference |
| EFTA00008483 | 5 | 2026-03-03 | 432,674 | 432,982 | re-scan / OCR noise, no material difference |
| EFTA00008486 | 5 | 2026-03-04 | 377,561 | 378,057 | re-scan / OCR noise, no material difference |
| EFTA00008529 | 6 | 2026-03-16 | 2,486,456 | 2,486,172 | readable: birth year and age-14 year removed |
| EFTA02730271 | 12 | 2026-03-04 | 499,740 | 499,449 | readable: surname removed |
| EFTA02730274 | 12 | 2026-03-04 | 4,848,480 | 4,930,503 | re-scan / OCR noise, no material difference |
| EFTA02730741 | 12 | 2026-03-07 | 12,399,725 | 12,391,158 | readable: telephone numbers, account identifiers and an email removed; two names revealed |
| EFTA02731082 | 12 | 2026-02-19 | 7,450,460 | 7,438,419 | re-scan / OCR noise, no material difference |
| EFTA02731200 | 12 | 2026-02-19 | 1,389,567 | 1,389,197 | readable: state name revealed |
| EFTA02731226 | 12 | 2026-03-30 | 2,267,915 | 2,270,008 | re-scan / OCR noise, no material difference |
| EFTA02731260 | 12 | 2026-03-03 | 22,470,773 | 22,446,766 | re-scan / OCR noise, no material difference |
| EFTA02731393 | 12 | 2026-02-19 | 3,506,094 | 3,499,138 | re-scan / OCR noise, no material difference |

### A.2 FBI tip intakes changed after January 30

Categories are reported in aggregate in section 4.5 only, so that no file can be matched to a removed tipster location.

| File | Data Set | Last-Modified |
|---|---|---|
| EFTA00020457 | 8 | 2026-03-16 |
| EFTA00020462 | 8 | 2026-03-16 |
| EFTA00020470 | 8 | 2026-03-16 |
| EFTA00020473 | 8 | 2026-03-16 |
| EFTA00020476 | 8 | 2026-03-16 |
| EFTA00020477 | 8 | 2026-03-16 |
| EFTA00020479 | 8 | 2026-03-16 |
| EFTA00020481 | 8 | 2026-03-16 |
| EFTA00020487 | 8 | 2026-03-16 |
| EFTA00020491 | 8 | 2026-03-16 |
| EFTA00020493 | 8 | 2026-03-16 |
| EFTA00020495 | 8 | 2026-03-16 |
| EFTA00020497 | 8 | 2026-03-16 |
| EFTA00020501 | 8 | 2026-03-16 |
| EFTA00020505 | 8 | 2026-03-16 |
| EFTA00020506 | 8 | 2026-03-16 |
| EFTA00020508 | 8 | 2026-03-16 |
| EFTA00020509 | 8 | 2026-03-16 |
| EFTA00020514 | 8 | 2026-03-16 |
| EFTA00020515 | 8 | 2026-03-16 |
| EFTA00020517 | 8 | 2026-03-16 |
| EFTA00020520 | 8 | 2026-03-16 |
| EFTA00020523 | 8 | 2026-03-16 |
| EFTA00020524 | 8 | 2026-03-16 |
| EFTA02858497 | 12 | 2026-03-05 |

## Appendix B. The Maxwell docket and citation check

### B.1 Court filings held

*United States v. Maxwell*, 1:20-cr-00330 (S.D.N.Y.), docket entries 847 to 878 (January 31 to December 10, 2026), retrieved December 12, 2026 from the public RECAP archive (CourtListener, mirrored at the Internet Archive). 50 files, 199,340,696 bytes, each listed with entry, attachment, filing date, description, size, SHA-256 and source URL in `MANIFEST.jsonl` (SHA-256 `668aa27da95f3ec87a23cd7b9b58d7ce50bf5e79cd4586d5c6aaa6a4ad291634`). Entries 860, 868, 873 and 877 are sealed and not held.

### B.2 Cited documents that the DOJ withdrew or changed

| Document | Data Set | DOJ action after January 30 | Cited pages | Cited in (docket entry) |
|---|---|---|---|---|
| EFTA00006970 | 4 | withdrawn, restored identical | 1 | 878 |
| EFTA00008631 | 6 | withdrawn, restored identical | 1 | 878 |
| EFTA00008892 | 6 | withdrawn, restored identical | 2 | 878 |
| EFTA00008920 | 6 | withdrawn, restored identical | 5 | 867, 874, 878 |
| EFTA00009016 | 7 | withdrawn, restored identical | 1 | 874 |
| EFTA00009116 | 7 | withdrawn, restored identical | 5 | 867, 874, 876, 878 |
| EFTA02731082 | 12 | changed February 19, re-scan only | 37 | 867, 874, 878 |
| EFTA02731226 | 12 | changed March 30, re-scan only | 1 | 867 |

### B.3 Method notes

Page-to-document mapping used our catalogue's page ranges only where a range's length equalled its page count; one malformed range otherwise absorbed several hundred citations. Pages not mapped by range were searched for their printed EFTA stamp. The 806 unmapped pages are recorded, not estimated.
