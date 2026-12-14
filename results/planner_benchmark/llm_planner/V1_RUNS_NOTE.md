# Runs of language-model prompt v1 on the earlier sets: note written before the runs

Written 2026-12-14 after prompt v1 was committed (3b6994f, 16:59:53) and
before any run of it, and before request sets G and H existed as items.

- Prompt v1 was repaired by an isolated session from set F only. Set F is
  therefore its repair source and no cell of sets A to F is blind to v1: the
  prompt was committed after those sets were run on every other version.
- Three independent sessions run v1 on set F (the first is the scored run; the
  other two measure run-to-run spread, as for v0). One session runs v1 on each
  of sets A to E, as a regression check: to see whether the repair changed
  what v0 did on requests that are not in its repair source.
- None of these cells enters a transfer reading. The transfer reading of v1 is
  pre-registered for sets G and H, blind to both prompts, in
  `heldout_gh_preregistration.md`.
- The brief of every planning session is rendered by
  `scripts/heldout_session_briefs.py` and differs from the brief of the v0
  sessions only in the prompt file and the output names.
