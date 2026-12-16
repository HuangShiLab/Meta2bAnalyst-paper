# Review round 5 — synthesis

Written on 2026-12-14 after the three reports were frozen (commits 35319ee and
earlier): `review_2026-12-14_nature-reviewer-round5_R1.md` (6 Major, 13 Minor),
`_R2.md` (6 Major, 23 Minor), `_R3.md` (7 Major, 13 Minor). No report is marked
Blocking. The manuscript reviewed is v6 (commit e84392a). The packet was not
changed between the launch of the three reviewers and the freezing of their
reports.

Each factual statement below was checked against the frozen files before this
synthesis was written; "confirmed" means the check reproduced the reviewer's
finding, "corrected" means the finding was right in substance and a detail was
different.

## 1. What the three reports agree on

1. **The numbers reproduce.** All three recomputed the abstract, Table 1, the
   transfer counts, the re-labelling counts and the platform audits from the
   frozen files and found them in agreement, apart from the localized errors in
   section 4.
2. **Scope (R1-M1, R3-M1, R2 "originality").** Only a rule planner was repaired.
   The title and abstract speak of analysis agents; the language-model planner
   was never repaired, so repair transfer for that class of planner is not
   measured. R1 and R3 offer the same two ways out: narrow the claims, or add
   one repair cycle for the language-model planner under the same protocol.
3. **The lead sequence is post hoc (R1-M3, R2-M4, R3-M2).** "28%, 21%, 4% and
   0% of the refusal failures that were open" was fixed after the runs, counts
   refusals gained and not refusals lost, and uses a different pool of papers
   for each repair. The readings fixed in advance were different in appearance:
   iteration 2 on set C and iteration 3 on set D met their rule, iteration 4 on
   set E did not, the pooled repairs on set F did. Net of losses the first two
   repairs carried about a sixth and a fifth of their in-distribution effect,
   not "about a quarter".
4. **The abstract is cleaner than the record (R1-M2, R3-M3, R1-m1, R2-m3, R2-m4,
   R3-m10).** Set A was not authored in isolation and includes a field review;
   six cells were measured twice; the labels, the repairs and the language-model
   arm come from one model family; the language model was run once. Set F's four
   searches were written by the working session after every result on sets A to
   E was known (confirmed: the brief was committed at 13:51, the language-model
   plans for sets A to E were written 13:13 to 13:46, and no other session
   wrote it). The sentence "to remove the last choice the planner's author had
   made in building a test" is wrong and is withdrawn.
5. **The instrument (R1-M5, R2-M5, R3-M4).** 133 of 381 requests are flagged
   debatable by at least one labelling session and the text never counts them;
   the rule's later parts were written after the rule-planner results on sets A
   to E existed; the analysis "without the disputed requests" is identical under
   both label sets by construction; the language-model arm was run after all
   four repairs with a prompt that states the refusal contract.
6. **The language-model arm (R1-M6, R3-M5, R2-M6).** One model, one prompt, one
   run per set; the prompt was written at 13:12 after the rule planner's
   failure classes were on record; its planning sessions' brief is not in the
   packet; per-set results for sets A to D are not in the text; the second-label
   counts are not in the text.
7. **"Shipped" is rule mode (R2-M6, R1-M6, R3-M5).** The configuration a user
   runs was never measured; in the simulation it is better on exact planning and
   worse on refusals than rule mode.
8. **Readability (R3-M6, R1-m13, R2 "readability").** Plan, refusal and exact
   are used before they are defined; the model is not named in the main text;
   Table 2, Fig. 3c and Fig. 4d are never cited; Fig. 1b repeats Table 1; the
   abstract is a list of counts without a sentence saying what a reader should
   do differently.
9. **Platform audits (R2-M1, R2-M2, R3-M7).** "14 of 161" counts work before an
   abundance table, which the platform refuses by contract; the audited plans
   were made by a model the platform no longer calls; "the entity resolver's
   role-synonym tier is the mechanism behind both" is false for the
   own-cohort comparison; the probe rate depends on whether the 168
   `emp_release1` probes are counted (8.8% over 455, 14.3% over 265); "silently"
   sits uneasily with a web interface that shows corrections, because the replay
   used the one-call endpoint.
10. **Blinding evidence (R2-M3, R1-m6, R3-M3).** For iterations 2 to 4 the
    earliest evidence of the freeze is a hash the working session wrote into a
    paper-repository commit; the software commit of the same content follows the
    first run. The same-commit pattern that qualified set B for iteration 1 and
    set C for iteration 2 was not applied to set D for iteration 3 (confirmed
    from `BLINDING_TIMELINE.md`: the hash of iteration 3 is first recorded in
    ff15395, the commit that holds set D's items).

## 2. New measurements this round

The reviewers name two measurements that the frozen files cannot supply and
that the automated workflow can make: a repair cycle for the language-model
planner, and a set whose queries are written by a party blind to all results.
Both are made, under the protocol, before the manuscript is revised.

**N1. A repair cycle for the language-model planner.**

- An isolated session is given prompt v0, set F with both label sets, v0's
  plans and scores on set F, the failure classes and the reference rule, and
  writes prompt v1 and a change log. It sees no other set and no rule-planner
  output.
- v1 is frozen (SHA-256) and committed. Set F is then v1's repair source.
- Two new request sets, G and H, are authored by two isolated sessions under
  the same procedure as set F, with one difference: their searches, layer
  requirements and date windows are written by an isolated session that is
  given only the platform's scope statement, the Europe PMC query syntax and
  the list of papers already used. It sees no request, no reference answer, no
  planner output and no result, and does not run the searches.
- The readings are fixed and committed before the first run on G and H.
- One run per version per set: five rule versions (frozen containers),
  language-model v0 and v1. Three runs of each language-model prompt are made;
  the first is the scored run and the other two measure run-to-run spread. v1
  is also run once on sets A to F as a regression check; none of those cells is
  blind and none enters a transfer reading.
- Two isolated labelling sessions label G and H under the one written rule.

**N2. Run-to-run spread of prompt v0.** Two further independent runs on sets E
and F, under a note committed before the first repeat
(`llm_planner/REPEAT_RUNS_NOTE.md`).

**N3. Coverage by level.** The 161 audited analyses are classed as "before a
table" or "on a table" and by data type under a rule committed before the
classification (`COVERAGE_LEVEL_RULE.md`), so that coverage can be reported over
the analyses the platform could in principle plan.

**N4. Session ledger.** Every agent session of this study is listed from the
session records with its brief, start and end time, duration and token counts
(script, `results/session_ledger/`).

**Not measurable now.** The platform's own model endpoint answered HTTP 429 to
a probe made on the afternoon of 2026-12-14 (before 16:20) (as on the morning of the same day). The
shipped configuration with its own fallback prompt, plans generated with the
model the platform uses now, and the browser-level suite therefore stay
unmeasured and are said to be (items U3 and U10). A second model family for the
language-model arm and the labels, domain-expert labels, a human reconstruction
of a Methods section, the funding statement, author approval and the Zenodo
archive need the authors (U1, U2, U4, U5, U7, U8, U11).

## 3. Disposition of every Major Concern

| ID | Theme | Disposition (each verified in the implementation record at the end of this file) |
|---|---|---|
| R1-M1, R3-M1 | scope | N1. The title, abstract and Introduction state the two planner kinds that were repaired and say that repair transfer was measured for one rule planner and one language-model prompt of one catalogue. |
| R1-M2 | who specified sets E and F | Withdrawn sentence; the text says who wrote the searches of sets E and F, when, and with which results in view; sets E and F are given separately wherever a pooled number appears; sets G and H have queries written by a session blind to all results (N1). |
| R1-M3, R2-M4, R3-M2 | post hoc lead sequence | The readings fixed in advance are reported first; the fractions are labelled post hoc, given net and gross, on one common basis (each version against the baseline on the sets blind to every version); "less with each repair" is removed unless the common basis supports it. |
| R1-M4 | paired paper-level analysis | Per-paper changes, a paired cluster bootstrap of the difference and a sign count for both endpoints, in Fig. 2 and Table S11; the abstract says which gain is consistent across papers. |
| R1-M5, R3-M4 | instrument | Debatable counts by set and label type in the text; every reading repeated without the debatable requests (replacing the row that was identical by construction); the rule's parts dated and attributed; the order in which the language-model arm was run; the language-model planner's second-label counts; the limits of one model family stated in the abstract. Second model family and expert labels remain for the authors (U4, U5). |
| R2-M5 | meaning of "exact" | The number of reference answers that rest on an approximation or a "-style" module is counted per set; headline scores are recomputed with those requests excluded; the two failed uniformity checks are discussed with the nominal levels. |
| R1-M6, R3-M5 | language-model arm | Prompt provenance stated; per-set results in the text; N2 and the three runs of N1 give the spread; the planning sessions' brief in the evidence (N4); "did not need repair" replaced by what was observed; the development-set contrast attributed to model and context jointly; every sentence about the shipped configuration says "simulated". |
| R2-M1, R3-M7 | paper-to-plan evidence | N3; coverage reported over analyses on a table of microbiome or metabolome data, per paper as well as pooled; the generating model and the fixture parameters stated as limits of the audit; the cohort's provenance disclosed in the Results; no human comparator, said. |
| R2-M2 | one mechanism behind two failures | The mechanism claim is restricted to cross-study substitution; the probe rates are given with and without the `emp_release1` probes, with identical-name and role-synonym hits separated, and with the naming pairs behind the misses. |
| R2-M3, R1-m6 | blinding evidence | A uniform rule: a cell is blind only when the freeze is evidenced in an earlier commit than the one holding the set's items; the same-commit cases (B × iteration 1, C × iteration 2, D × iteration 3) are all qualified. Table S8 gains the software commit time and says which repository evidences each freeze. Both repositories are public, and the GitHub push record is added as an independent latest time. "Round 15" is explained from the software repository's round log. |
| R2-M6 | "shipped" | Rows labelled "rule mode"; the abstract and Limits say the shipped hybrid is unmeasured; the provider check above is reported. |
| R3-M3 | abstract | Rewritten so that each statement carries its qualification. |
| R3-M6 | readability | An early paragraph defines plan, refusal, exact, routed and supported; terms are defined at first use; the model is named in the main text; display items are consolidated and every one is cited; platform-audit detail moves to the Supplement. |

## 4. Disposition of every Minor Comment

Factual errors, confirmed unless marked:

- Fig. 3b: bars drawn top to bottom while the row labels read bottom to top
  (confirmed) — redrawn; the fourth row replaced by "without the debatable
  requests" (R3-m1, R1-m4).
- Fig. 4a: the own-paper run shows 3 of 10 values because alias, colour-variable
  and first-formula-term tiers are not drawn (confirmed) — mapped into "attached
  by name"; "11 steps" corrected to the number of analysis steps (R2-m9, R3-m2).
- Fig. 1a: an unformatted date template in the axis title (confirmed) — fixed
  (R1-m5, R2-m15, R3-m4). Rasters are supplied at 600 dpi and no text is below
  7 pt.
- 167 report-polishing calls: the frozen summary and Table S29 say 107
  (confirmed) — corrected (R2-m1, R3-m3).
- 28 papers against 29 sources: set A includes a field review (confirmed) —
  "28 research papers and one field review" everywhere, one range per set
  (R1-m1, R2-m2, R3-m10).
- Table S31 reports an earlier run (49 executed) than Table S21 (50 of 60)
  (confirmed) — labelled as the first report and superseded (R2-m6, R3-m11).
- Coverage bookkeeping: steps of the IBD and prediabetes plans are neither
  linked to an analysis nor listed as unmatched (confirmed for both plans) —
  the lists are reconciled by script and the unaudited steps are reported
  (R2-m7).
- Table S25 lacks one false hit (confirmed: 38 in the file, fewer rows in the
  table) — fixed (R2-m8).
- Own-cohort plan: two grouping variables were replaced and three reference
  levels defaulted (confirmed in Table S21) — stated (R2-m10).
- Statement S2: the plan's step failed; the corrected run gives R² 0.012 and
  P 0.42 (confirmed) — reworded (R2-m11, R3-m8).
- 810 against 0 against 904 significant species (confirmed) — reported, the
  discrepancy stated as unexplained (R2-m12).
- Methods say the generating model is recorded in each fixture; one plan has
  no record (confirmed) — corrected (R2-m13).
- Iteration durations and token totals had no source in the packet: the
  session record gives token counts (the source of the quoted range) and no
  start time for any repair; the durations are removed and replaced by the
  intervals between consecutive hash records (R1-m8, R2-m14).
- Set B and set F language-model outputs were each written by one session in
  two parts (confirmed from the session record) — stated (R2-m5).
- "At least five analysis steps" and "received only the module catalogue and
  the papers": set B used four steps and the sessions also received the
  reference rule — corrected; the procedure is described set by set and the
  briefs of sets B to F are exported from the session record (R1-m2, R2-m17).
- "The next day" for the baseline hash: the date is given (R1-m7, R3-m9).
- The decision rules for sets E and F were committed after the working session
  had read the items — the order of events is stated (R1-m9).
- Results by language — table in the Supplement and one sentence in the text
  (R1-m10).
- The set F decomposition sentence leaves out "part of the reference" — added
  (R1-m3).
- Legends made self-contained, with counts; sub-panels of Fig. 4d lettered;
  the own-data table moved to the Supplement (R3-m6).
- The claim checker now records the computed value beside every string and
  covers the Methods; the cover letter describes it accurately (R2-m19,
  R3-m3).
- Cover letter: no assertion of author approval; funding placeholder kept and
  listed (U1, U2, U8); the "six request sets built in isolation" sentence
  corrected (R1-m12, R2-m20, R3-m13).
- Table S34 and Table S1: "six blind, pre-registered request sets" corrected;
  comparator figures cited or removed; the 2bRAD tools remain uncited with the
  reason (U6) (R2-m21).
- "Silently": the execution path is specified and where corrections are shown
  is stated (R2-m22, R3-m7).
- Duplicate sentence in Methods deleted; the earlier claims located (no
  preprint exists; they were made in the software repository's development log)
  (R2-m23, R3-m12).
- Callouts of every display item and Supplementary item (R2-m16, R3-m5).

## 5. Items that stay with the authors

Unchanged: U1, U2, U4, U5, U6, U7 (now: both repositories are public; the
Zenodo archive and the image snapshot are not made), U8, U9, U10, U11, U12.

## Implementation record (appended after the work, 2026-12-16)

Every item of the synthesis was implemented and measured; nothing was deferred silently.

- **N1 (three independent runs of the language-model planner per set).** Prompt v0 three times on sets E, F, G and H; prompt v1 three times on F, G and H. E: 14, 14, 13 of 15 exact, 52, 53, 54 of 55 refusals. F: 34, 34, 34 and 46, 45, 50. G: 13, 13, 13 and 25, 25, 25. H: 16, 17, 15 and 48, 46, 46. The model behind every run is recorded (`results/planner_benchmark/llm_planner/RUN_MODELS.json`, derived from the session ledger): GLM-5.4 for the runs of 2026-12-14, GLM-5.3 for those of 2026-12-16, the account's use cap having stopped the earlier version; no within-set comparison spans the change except where the table says so.
- **N2 (a prompt repaired under the same protocol).** An isolated session wrote prompt v1 from set F only; frozen and committed 2026-12-14 16:59 (2b29fe22) before sets G and H existed. On F it refuses 51 of 55 against v0's 46, exact unchanged at 34 of 36.
- **N3 (blind sets authored blind to every result).** `heldout_gh_queries.json`, committed 2026-12-14 before either authoring session started, fixed the searches, layer requirements and non-overlapping date windows. Set G (42 requests, 4 papers, 2022-01-01 to 2024-06-30) and set H (67 requests, 4 papers, 2024-07-01 to 2026-11-30) were each authored by an isolated session blind to every result and validated by the project validator. Readings R1–R6 were registered and committed before any run on either set.
- **Results of the registered readings.** R1 (iteration 4 against the baseline): transferred without loss on G (16→24 of 27 refusals, 11→13 of 15 exact), on H (37→42 of 50, 9→11 of 17) and pooled (53→66 of 77, 20→24 of 32); the same repair had failed this reading on set E. R2 (prompt v1 against v0, same model): transferred without loss on G (25→27 of 27, exact unchanged) and pooled (73→75 of 77); on H alone it changed nothing (48→48 of 50), which by the registered rule is a failure to transfer. R3: the generic prompt reproduced the shipped rule planner's level on both sets. R4: the spread above. R6: no further iteration of either planner followed.
- **Coverage by level, completion audit, session ledger, typed-numeral audit, number placeholders** — all implemented as described in the disposition tables above; the claim checker passes 18 of 18 checks and the typed-numeral allow-list accounts for all 230 data-like numerals with a reason.
- **The manuscript** was rebuilt around the eight sets (main text 4,996 words, five figures, one table) with every number substituted from the frozen JSON by placeholder.
