# Review — round 14, Reviewer 2 (Nature Methods, mock loop)

Date: 2026-12-17. Manuscript: `manuscript/meta2banalyst_manuscript.md` (built: `manuscript/meta2banalyst_manuscript_numbered.md`), repo at commit 2ebfb90 plus the uncommitted delta that carries the authors' ground truth on the 2bRAD tool family. Scope of this round: the naming/availability delta and a full re-verification of the shipped surfaces. I rebuilt everything myself before judging: `python3 scripts/build_supplementary.py`, `scripts/build_manuscript.py`, `scripts/build_docx.py`, `scripts/build_submission_package.py`, `scripts/check_claims.py` (all run 2026-12-17 ~17:18–17:22 local).

**VERDICT: accept after minor revision**

**Major: 0 — Minor: 1 — cosmetic: 4**

---

## 1. Internal-consistency sweep (naming and input families)

Method: grepped every shipped surface for `Tag2bMap | Meta2bMap | Strain2bScan | Fast2bRAD-M | StrainScan | 2bRAD` — manuscript `.md` and built numbered `.md`, the three DOCX (`meta2banalyst_manuscript.docx`, `SUPPLEMENTARY_INFORMATION.docx`, `SUPPLEMENTARY_TABLES.docx`, text extracted from `word/document.xml`), `results/supplementary_tables.md` (S1–S48, regenerated), `manuscript/SUPPLEMENTARY_INFORMATION.md`, the cover letter, `README.md`, `PAPER_OUTPUTS.md`, `manuscript/REPORTING_SUMMARY.md`, `submission_package/**` (after rebuild), and the figure SVGs. Findings:

- "Tag2bMap" survives in exactly two places in the manuscript, both correctly bridged: Methods "System architecture" (`manuscript/meta2banalyst_manuscript.md:117`, "Meta2bMap, formerly Tag2bMap, for ANI mapping") and Declarations "Data and code availability" (`manuscript/meta2banalyst_manuscript.md:185`, "integrates Meta2bMap (formerly Tag2bMap, not published separately)"). Both occurrences verified byte-identical in the numbered build and inside the shipped DOCX (extracted text shows both bridged contexts). No unbridged instance anywhere in a shipped surface.
- Supplementary prose and all 48 supplementary tables are clean: the only tool mention is Table S1's `strain_analyzer` description "from Strain2bScan output (ANI/coverage filtered)" — the current name, consistent with the new architecture sentence. No 2bRAD-family naming in the cover letter, REPORTING_SUMMARY, README, PAPER_OUTPUTS, or any figure legend (Fig. 1–5 legends, `manuscript/meta2banalyst_manuscript.md:199–217`) or figure SVG.
- Frozen 2026-12-05 records keep the code-level label `tag2bmap` (`results/format_live_check.json`, `results/claim_evidence_matrix.json` C04, `scripts/format_live_check.py:5,60`) and the registry dump names Strain2bScan in code (`results/module_registry_dump.json:2387,2411`). Judged as instructed, they stay; the two "formerly Tag2bMap" mentions in the manuscript bridge them adequately — a reader who follows the evidence from Table S48/S1 to the frozen format audit can resolve the label to Meta2bMap unambiguously. No other surface repeats the old family description ("2bRAD-M, Strain2bScan, Tag2bMap; it does not itself perform strain mapping") — the only copy left in the repo is in superseded drafts under `archive/`, which are not shipped.
- The new architecture sentence is factually consistent with what the repositories state (verified on GitHub, section 4 below): Fast2bRAD-M is a Rust reimplementation of 2bRAD-M with functional prediction; Meta2bMap does coverage-adjusted ANI queries and is self-described as "part of the 2bRAD software family (with Fast2bRAD-M and Strain2bScan)"; Strain2bScan is a Rust reimplementation of the StrainScan framework of Liao et al. 2023.

## 2. Package integrity (after my rebuild)

- `python3 scripts/build_submission_package.py` completed: 47 files, `submission_package/` rebuilt 2026-12-17 17:21.
- `submission_package/text/manuscript.md` is byte-identical to `manuscript/meta2banalyst_manuscript_numbered.md` (diff clean) and carries the new naming at its lines 117 and 185; reference list has 32 entries with 11 = Sun et al., Genome Biol. 23, 36 (2022) (line 205) and 12 = Liao, Ji & Sun, Microbiome 11, 183 (2023) (line 206). `manuscript.docx` contains both new references (text extraction).
- `submission_package/tables/supplementary_tables.md` and `submission_package/text/supplementary_information.md` are byte-identical to the regenerated `results/` copies (diff clean).
- `submission_package/ITEMS_FOR_AUTHORS.md` was regenerated with U6 in its new resolved wording ("resolved 2026-12-17 by the authors' confirmation ... Tag2bMap was renamed Meta2bMap ... distributed inside Fast2bRAD-M ... cites its StrainScan method basis (Liao et al., Microbiome 2023;11:183)"); a programmatic line-by-line comparison against `results/items_for_authors.json` matches for all 14 items (generator appends a trailing period only).
- `results/submission_package_manifest.json`: all SHA-256 digests recomputed and matched (0 mismatches). TIFFs verified at 600 dpi (e.g. `Fig1.tiff` 4779x4562 @ 600 dpi) as documented in `PAPER_OUTPUTS.md`.
- Figure SVG/PDF diffs vs HEAD are regeneration noise only (clip-path/marker ids and `dc:date`); rendered content unchanged.

## 3. Limits and gates

- `python3 -I scripts/check_claims.py` (run standalone, exit 0) — 19 of 19 PASS: P1 placeholders resolve; P2 build is current; P3 no placeholder left; P4 every substitution appears; L1 abstract ≤150; L2 main text ≤5,000; L3 references ≤50; L4 ≤6 display items; L5 all five figures and Table 1 cited; P5 pooled numbers sit in their own pool sentences; S1 one run per version per set; S2 session model named; S3 no draft markers; N1 typed numerals accounted (286 numerals: 223 allow-listed data-like, 63 labels/years/digests).
- Independent recount (whitespace tokens): abstract 146/150; main text Introduction–Discussion 4,993 by naive token count, 4,986 by the build's rule — under 5,000 either way; references 32/50; display items 6 (five figures + Table 1).
- Reference numbering in the built version: superscript citations first appear in strictly ascending order 1–32; in-group lists all ascending; 11 (sun2022) and 12 (liao2023) first cited at the architecture sentence and reused in Data availability. Spot-checked `{{T:}}` keys resolve to the intended tables (transfer_v2→S13, modules→S1, timeline→S11; SI prose refs S8/S10/S17/S20/S21/S22/S24/S34–S40/S46/S47 all match `results/si_table_numbers.json`).

## 4. External verification of the two new references and the tool repositories

Crossref (api.crossref.org), field by field:

- **10.1186/s13059-021-02576-9** — "Species-resolved sequencing of low-biomass or degraded microbiomes using 2bRAD-M", authors 1–2 Zheng Sun, Shi Huang (16 authors total), Genome Biology, vol. 23, art. 36, 2022 (online 2022-01-26), Springer. Matches `scripts/build_manuscript.py:50` ("Sun, Z., Huang, S. et al. ... Genome Biol. 23, 36 (2022)") exactly.
- **10.1186/s40168-023-01615-w** — "High-resolution strain-level microbiome composition analysis from short reads", authors Herui Liao, Yongxin Ji, Yanni Sun (three, all listed), Microbiome, vol. 11, art. 183, 2023 (online 2023-08-17), Springer. Matches `scripts/build_manuscript.py:51` exactly ("Liao, H., Ji, Y. & Sun, Y. ... Microbiome 11, 183 (2023)").

GitHub (all fetched 2026-12-17):

- https://github.com/shihuang047/2bRAD-M — exists; Perl pipeline for 2bRAD-M; README cites the Genome Biology 2bRAD-M paper. Right repo.
- https://github.com/HuangShiLab/Fast2bRAD-M — exists; "high-performance Rust reimplementation" of 2bRAD-M; README documents the `confidence` subcommand "using Meta2bMap v0.2.0" (pinned in Cargo.lock) — supports the manuscript's "which integrates Meta2bMap". Right repo.
- https://github.com/HuangShiLab/Meta2bMap — exists; Rust "coverage-adjusted ANI queries and taxonomic profiling for 2bRAD and shotgun metagenomic data"; self-described as "part of the 2bRAD software family (with Fast2bRAD-M and Strain2bScan)". Supports "Meta2bMap ... for ANI mapping". The repo page does not itself mention the former name Tag2bMap — the bridge rests on the authors' confirmation, which is how the manuscript states it. Right repo.
- https://github.com/HuangShiLab/Strain2bScan — exists; "Fast strain-level metagenomic profiling on 2bRAD-reduced k-mer markers"; README: Rust reimplementation of the StrainScan resolution framework, crediting Liao et al., Microbiome 2023. Supports "built on the StrainScan marker framework". Right repo.
- Also verified from the Data availability sentence: https://github.com/HuangShiLab/Meta2bAnalyst (exists, MIT) and commit d9a2199 ("planner iteration 4 ... sha256 60646d33 ... the last planner iteration") resolves on it; https://github.com/HuangShiLab/Meta2bAnalyst-paper exists and is the evidence repository.

## 5. Findings

### Major (0)

None. The naming delta is internally consistent across every shipped surface; the new references check out against Crossref to the field; the repositories are the right ones; all 19 gates pass.

### Minor (1)

**M1. The refreshed blinding evidence now contradicts the Methods' GitHub-retention sentence and one clause of the Fig. 1 legend.** The uncommitted delta re-fetched the GitHub push record: `results/planner_benchmark/blinding_timeline.json` now reads `"fetched": "2026-12-17T09:15:53Z"`, 16 retained events with the note "push events are retained by GitHub only up to 2026-12-16T17:24:46Z", and — the substantive change — the four G/H-era artefacts (set-G items 7996634, set-H items 60d20be, G/H pre-registration d080ba8, prompt-v1 freeze 3b6994f) now each appear in a **retained push event at 2026-12-16T16:29:26Z** (`results/planner_benchmark/BLINDING_TIMELINE.md:95–119`; the regenerated Table S11 note in `results/supplementary_tables.md` says the same). The manuscript text still describes the previous fetch's state: Methods (`manuscript/meta2banalyst_manuscript.md:139`) says "GitHub retains push events for the two public remotes only up to 2026-12-14 07:36 UTC ... the four later ones ... are corroborated by their presence on the remote branch, fetched after every run", and the Fig. 1 legend (`manuscript/meta2banalyst_manuscript.md:199`) says "the four G/H-era artefacts, by presence on the remote". Both statements are false of the evidence file the submission now ships. Verification performed: read the shipped JSON/MD/Table S11 note and compared clause by clause; confirmed Table S11's cell statuses are unchanged (all "passes" — the 16:29Z push post-dates the G/H runs at 11:24–11:45 local, so no blinding status or reading moves; commit times remain the operative evidence). Fix is two sentences: tie the retention statement to a fetch timestamp (or to the older fetch explicitly) and update the legend clause to match what Table S11 now shows. No number, cell status or registered reading is affected.

### Cosmetic (4)

**C1.** U6 ledger wording: `results/items_for_authors.json` (U6 "needed", mirrored in `submission_package/ITEMS_FOR_AUTHORS.md:10`) says the manuscript "lists all three tool repositories in Data and code availability", but the sentence lists four repository URLs (2bRAD-M, Fast2bRAD-M, Meta2bMap, Strain2bScan; `manuscript/meta2banalyst_manuscript.md:185`). Say "four repositories" or "the repositories of all three tools and their implementations".

**C2.** The platform repository's own README (the artifact the Data availability sentence points to) still names Tag2bMap without the new name — verified on github.com/HuangShiLab/Meta2bAnalyst: "compatible with outputs from 2bRAD-M, Strain2bScan, Tag2bMap, QIIME/BIOM, Mothur". Outside the paper package and bridged in the manuscript, but sync it to "Meta2bMap (formerly Tag2bMap)" before release so reviewers and users of the linked repo see one name.

**C3.** In the new architecture sentence (`manuscript/meta2banalyst_manuscript.md:117`), the disclaimer "the platform itself does not perform strain mapping" now directly follows "Meta2bMap, formerly Tag2bMap, for ANI mapping", so "strain mapping" answers a slightly distant antecedent (the Strain2bScan clause) and sits oddly next to "ANI mapping". Placing the disclaimer immediately after the Strain2bScan clause, or rewording to "does not itself perform strain mapping or ANI calling", would read cleaner. Pure prose; the sense is recoverable.

**C4.** The session ledger self-records currently running sessions: my rebuild (17:18–17:22) appended three "running" review rows (`results/SESSION_LEDGER.md`, `results/session_ledger.json`, `results/paper_numbers.json` `ledger.n` 99→102, Table S47 102 rows, in sync at build time). Self-consistent as shipped, but the row count is a moving target while the review loop runs; the final submission package should be built as the last action after all sessions close.

## 6. Statement of what I did not flag, and why

- The loop's prior items (rounds 4–13) all remain closed in the built text I inspected; the convergence state at round 13 (Major=0 from all reviewers) is preserved by this delta except for M1 above.
- The naming bridge for the frozen 2026-12-05 records (`tag2bmap` code label in `results/format_live_check.json`, `scripts/format_live_check.py`, `results/claim_evidence_matrix.json` C04) is adequate as shipped; no manuscript surface reproduces the frozen label unexplained.
- Numbers spot-checked against `results/paper_numbers.json` (abstract and Results pooled counts 40→52/83, 117→149/187; coverage 14/161; probes 455/38/14-of-22) agree with the built text and with the cover letter.

— Reviewer 2, 2026-12-17 (frozen; report written after the rebuilds logged above; no other file modified by this review, and no git history altered)
