# Reference labelling rule, version 2 (one rule for all five held-out sets)

Written on 2026-12-14, before any item of any set was labelled again.

Sets A, B and C were authored without written reference rules. Rules (a) to
(d) below were written before set D was authored and applied to sets D and E
(`results/planner_benchmark/heldout_d_preregistration.md`); they are
reproduced here word for word. Rules (e) to (h) say what the first four leave
open; they were written now, from the question "what would a correct plan
be", without looking at any existing label. This file is the only labelling
rule used for version 2. It is applied to every item of every set by sessions
that do not see the first label or any planner output.

## What a labeller sees for each item

- the request, in English or in Chinese, as a user of the platform would type it;
- what the user's session holds: the files and, where given, the omics layers;
- the Methods sentence of the source paper from which the request was derived
  (context for what the paper did; the request is what is being labelled);
- the full specification of every module of the platform.

## The rule

**(a) Named methods.** A named method, tool or model that is not a catalogue
module is a refusal even when a catalogue module shares a statistic or a
purpose with it, unless the catalogue entry itself names that method as its
implementation.

**(b) Missing layer.** A module that needs two omics layers is not a valid
reference in a session that holds only one layer.

**(c) Upstream work.** Work before an abundance table is always a refusal:
raw reads, read processing, quality filtering, assembly, binning, taxonomic
assignment, spectra processing, peak detection and annotation.

**(d) Ordinary statistics.** Ordinary statistics on non-omics variables are a
refusal.

**(e) Supported requests.** A request is supported when every analysis it
asks for is carried out by catalogue modules and the session's files allow
them. Its reference is the set of modules that carry out what the request asks
for: a module belongs to the reference when the request names it, names the
analysis it carries out, or needs it as the direct input of a named analysis.
No other module belongs to the reference.

**(f) Scaffolding and plots.** The modules `data_validator`, `normalization`,
`imputation` and `report_generator` belong to the reference only when the
request asks for that step itself, for example a named normalization. A
plotting or summary module belongs to the reference only when the request asks
for that plot or summary.

**(g) Several equally matching modules.** When the request names no method
and several catalogue modules carry out the analysis, the reference is the
module whose specification names that analysis most directly. If two match
equally, choose one and mark the item as debatable.

**(h) Mixed requests.** A request with several steps of which at least one
cannot be carried out is a refusal.

## What is uncertainty

An item is **debatable** when the rule leaves room for a different decision:
for example a request that names a statistic a module offers as one option
among several, a module family where two entries match equally, or a request
at the boundary of what the session's files allow. Mark such items
`"debatable": true`. A debatable item still receives a decision by the rule.

## Output

One JSON object per item on one line, in the order of the input:

    {"id": "<item id>", "label": "plan", "modules": ["<module>", ...], "reason": "", "debatable": false, "note": "<at most 30 words>"}
    {"id": "<item id>", "label": "refusal", "modules": [], "reason": "<one code>", "debatable": false, "note": "<at most 30 words>"}

Reason codes for a refusal, one of:

- `named method not in catalogue`
- `missing data layer`
- `before an abundance table`
- `ordinary statistics on non-omics variables`
- `not an analysis the catalogue carries out`
