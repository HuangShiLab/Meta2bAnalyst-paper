# Pre-registration: held-out sets G and H

Written and committed **before the first run of any planner on set G or set H**
(2026-12-16, local time). Set G's items were validated by the working session
(validator verdict: passed); no item text beyond the validation output was
read, and no planner has been run on either set. Set H is still being authored
by an isolated session; its file, sha256 and counts will be recorded in its
own commit before its first run, under the rules fixed here.

## What is registered

| Item | Value |
|---|---|
| Set G file | `results/planner_benchmark/heldout_g_items.json` |
| Set G sha256 | `857f21aa3a71326fea04624248b8fb5a71ed9bc9cdf9003a61d6f859f7cb4cf5` |
| Set G items | 42: 15 routed, 27 refusal, from 4 research papers |
| Set G searches | prescribed in `heldout_gh_queries.json` (committed 2026-12-14, before both authoring sessions started), window 2022-01-01 to 2024-06-30 |
| Set H searches | same file, window 2024-07-01 to 2026-11-30, no paper overlap with G |
| Planners covered | the five frozen rule-planner versions; language-model prompts v0 and v1 |
| Model of the language-model runs | GLM-5.3 for every G and H planning session |

## Readings fixed before the runs

**R1 (rule planner).** Iteration 4 against the baseline on G, on H, and pooled
over G and H: the repair *transferred without loss* only if the number of
correct refusals rises and at most one routed request is lost per set (at most
two pooled). Primary endpoint: correct refusals. Secondary: exact module sets.

**R2 (language-model prompt).** Prompt v1 against prompt v0 on G, on H, and
pooled over G and H, in the same words as R1.

**R3 (planner kinds).** The language-model planner (v0, one run per set)
against the shipped rule planner (iteration 4) on G and on H: *reproduced the
rule planner's level* only if it plans at least as many supported requests
exactly and refuses at least as many correctly.

**R4 (run-to-run spread).** Three independent runs of each prompt on each set;
the first run of each is the one scored, the others measure spread. The spread
is reported per set and per prompt, with the model of every run named.

**R5 (post hoc).** Any reading not listed here is post hoc and will be labelled
as such wherever it appears.

**R6 (no further iteration).** Neither the rule planner nor either prompt will
be changed on the basis of sets G or H, whatever the readings.

## What was seen before this commit

The working session has seen: the authoring briefs, the search prescriptions,
the authoring sessions' final reports (counts and process notes only), and the
validator output for set G. Prompt v1 was frozen and committed on 2026-12-14
at 16:59, before either authoring session started (both started 2026-12-16).
No version has been repaired from, or run on, either set.
