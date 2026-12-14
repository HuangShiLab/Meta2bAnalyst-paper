# Run-to-run spread of the language-model planner: note written before the repeat runs

Written 2026-12-14, before any repeat was launched, after every result on
sets A to F was known to the working session.

## Why

The rule planner is deterministic, so one run per set measures a version. The
language-model planner is not: its first runs were one session per set, and
the manuscript says its run-to-run spread is unknown. The repeats below
measure that spread. They are not a second attempt at a score.

## What is fixed in advance

- Prompt v0 (sha256 prefix a15c1706), the catalogue and the input files are
  the frozen ones of the first runs; the session brief is the brief of the
  first run with only the output file names changed.
- Sets E and F: two further independent sessions each (`set_E.plans.rep2.jsonl`,
  `set_E.plans.rep3.jsonl`, `set_F.plans.rep2.jsonl`, `set_F.plans.rep3.jsonl`).
- The first run of each set remains the scored run in every table. A repeat is
  never substituted for it, whatever it scores.
- Reported from the repeats, and from nothing else: the range (minimum to
  maximum) over the three runs of the counts of requests planned exactly and
  of correct refusals, per set; and the share of requests on which the three
  runs disagree with each other (plan, refusal or module set).
- The same rule is pre-registered for the language-model runs on request sets
  G and H in their own pre-registration.
