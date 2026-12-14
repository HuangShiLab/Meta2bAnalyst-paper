# Changelog: planner prompt, version 0 to version 1

Version 0's opening description, output forms and closing format sentences
are unchanged. New text: five ordered checks placed before the closing
sentences.

| # | What the change says | Set F ids and failure classes that exposed it | General or tied to set F's wording | Risk of wrong refusals or extra modules elsewhere |
|---|---|---|---|---|
| 1 | Frame: decide each request alone, run the checks in order, the first failing check gives a clarification; never return an empty module list. | None. | General. | None expected. |
| 2 | Check 1: work that produces an abundance table (read and spectra processing, taxonomic assignment of sequences, spectral annotation) is never carried out; operations on the values of a finished table and the mapping of metabolites to pathways are not such work. | None: version 0 refused all such requests. | General; list follows rule (c). | Low. A table-level step worded like read processing could be refused. |
| 3 | Check 2: statistics on variables that are not omics data are not carried out, except a module's analysis on omics data together with metadata variables. | None: version 0 refused all such requests. | General (rule d). | Low. An ordination-metadata analysis could be refused. |
| 4 | Check 3: a named method, model, algorithm, tool or software that no catalogue description names as what a module runs gives a clarification, even when a module shares the purpose, the statistic or the step; a related method with a name of its own is absent. | HF42, HF90 (missed refusal: unrelated plan returned); HF48 (missed refusal: scaffolding-only plan); HF40 (unrelated plan) only if its rule is read as a named method. | General (rule a). | Moderate. A request naming an ordinary statistic or a near-synonym of a listed option could be refused; row 5 limits this. |
| 5 | Check 3 guards: not a named method is a step asked for in general words even if the described variant is not a listed option (a named algorithm or model is); a listed statistic, index or option under the same, a synonymous or a broader name; a package named as the tool for a catalogue analysis. | None failed. Keeps version 0's correct plans on normalization, imputation and differential-test requests. | General. | A named algorithm read as general words gives a plan where a refusal is right. |
| 6 | Check 4: a request is supported only when every analysis can be run on everything it names; otherwise a clarification for the whole request, not a plan for the runnable part. A module works on what its description says. | HF66 (missed refusal: unrelated plan returned). | General (rule h). | Moderate. A secondary clause could be taken for an unsupported step; row 7 limits this. |
| 7 | Check 4: details of how one analysis is run are options of the one module that carries it out; no second module for the detail. | None under the second labels; HF19 and HF30 (under-planning) under the first labels. | General. | Under-planning where a request holds two analyses and one is read as a detail. |
| 8 | Check 5: plan exactly the modules that carry out the analyses asked for; a module is not chosen because its result bears on the question; a request to examine or assess a matter without asking for an analysis is not carried out. | HF37 (missed refusal: unrelated plan returned); HF12 (same class) if reached by it. | General (rule e). | Moderate. A loosely worded but supported request could be refused. |
| 9 | Check 5: when no method or statistic is named and several modules qualify, plan the most direct one, also when two match equally; an analysis asked for on a layer without a module is not carried out. | None: version 0 chose the direct module throughout. | General (rule g). | Low. With two equal matches the chosen module may differ from the reference. |
| 10 | Check 5: a module that relates two omics layers is not allowed in a one-layer session. | None: set F holds no such request. | General (rule b). | Low. A module wrongly judged two-layer would give a wrong refusal. |
| 11 | Check 5: data_validator, normalization, imputation and report_generator only when the request asks for that step; a presupposed step is not asked for; a plotting or summary module only when that plot or summary is asked for. | None failed; HF19 (under-planning) under the first labels is not repaired. | General (rule f). | Low. A requested preparation step read as presupposed gives under-planning. |

Not repaired. HF19, HF30, HF63 and HF80 failed only under the first labels:
the second labels equal version 0's output, so a rule changing them would fit
the first labelling alone. HF40 was left alone as well, because the two
labellings did not agree on it and check 3 leaves it to the reading of
whether a plain threshold rule is a named method.
