# Cover Letter

**To:** The Editor, *Nature Methods*

**Subject:** Submission of an Article — "Meta2bAnalyst: executable microbiome–metabolome workflows from sentences, papers, protocols and a visual builder, through one reliability layer"

Dear Editor,

We submit our manuscript for consideration as an Article in *Nature Methods*.

Analysis platforms for microbiome data are organized as menus. What they leave to the user is the step before the menu: turning an intention into the sequence of analyses that carries it out. The intention rarely arrives as a menu choice. It arrives as a sentence, as the Methods section of the paper a study was designed from, as a written protocol, or as a sketch of boxes and arrows. Meta2bAnalyst, the open platform we built, accepts all four and turns each into the same object, a plan over a typed registry of 80 modules, and every plan then passes through one executor layer that reconciles it with the user's data, retries a failing step at most once when a reference level or a covariate it names is missing, dropping the level or filtering the list to the columns the session holds, and stops a step with its error text rather than substituting another analysis; in the web interface, the corrections and refusals the executor foresees are shown before anything runs, and the paper compares what was shown with what the run did, step by step.

What is new, to our knowledge, is not any one capability but what every plan carries and the protocol by which the paper measures it; the paper claims process properties and a transferable evaluation protocol, not a gain over existing tools, which it does not measure. The paper-to-plan route turns a paper's Methods section into an executable plan for new data, with the quote each step came from; Paper2Agent makes a paper's analysis runnable again on its own data; this route carries only the text to new data, and the paper measures how much of a Methods section survives the transfer. Workflow environments already let a user save, list, share and run an assembled workflow again; here the saved object carries every step validated against a typed registry, every column-naming parameter resolved against the user's data with the tier recorded, and every correction shown in the web interface before anything runs. The eight-step protocol for multi-omic integration of a recent review ships as playbooks that load into the canvas as their steps.

The paper reports what we measured, in the order a reader would weigh it. The builder's round trip is exact where it was measured: a playbook plan saved and reloaded through the builder's API, in one session and on one cohort, is the plan, bit for bit, and its execution reproduces the original's outcomes and statistics across nine playbooks run three times, in one session, cohort, image and host; plans drawn on the canvas and saved and loaded by the page's own controls came back the same way in six of six plans. Under one parameterization per module and dataset, every module on every dataset the platform offers from its pages—720 cells over nine datasets, including public cuts of HMP2/IBDMDB, MetaCardis and a colorectal-cancer collection—completed or refused with a recorded error text and none crashed; 253 of the 261 refusal texts were classed alike by two sessions blind to each other and the other 8 only between a missing input and a condition the data does not meet, none as a fault; and the per-dataset parameter mappings, derived a second time blind, moved 3 of the 720 cells when the matrix was run under them; applied to the platform itself, the protocols that read every completed result, compare the preview with the run, exercise the retry on planted failures and hold each reimplementation to a reference test found defects in every component, each corrected and held by a regression test. Paper-derived plans execute but reconstruct only on the paper's data and vocabulary: between 9 and 17 analyses, of the 133 to 161 that two model sessions enumerated from four Methods sections, were carried with the paper's parameters; run exactly as written, 21 of the 27 recorded steps of those plans fail or differ from the reconciled run, and the corrections that redirect them are what the interface shows before anything runs. And under blind, run-once tests the natural-language planner's revisions transferred unevenly to unseen studies, which is why plans are shown before they run; the planner as released, run on every set afterwards, gave the last revision's verdict on every request but one; the detailed protocol of that evaluation is in the Supplementary Methods and every record is in the evidence repository.

We think the work will interest readers who build or use language-model agents for data analysis, microbiome and metabolomics researchers who want to reuse published analyses, and anyone who has watched a workflow silently run another variable than the one a paper named. The platform is open (MIT), deploys from one compose file with seven one-click demo datasets, three of them cuts of public studies, and every number the text quotes is substituted from the study's records by scripts shipped with the manuscript.

The manuscript is not under consideration elsewhere, and all authors have approved its submission. The authors declare no competing interests. Development of the platform's code and tests, the analysis, the blind authoring and labelling sessions, the readings of the evidence and the drafting of the manuscript were carried out in agent sessions of one language-model family, directed by the authors, as documented in the Methods; no language model is an author, and the authors take full responsibility for the content.

We suggest the following reviewers, drawn from the work cited; the authors have no recent collaboration with them.

- Jianguo Xia (McGill University) — web-platform analysis of microbiome and metabolomics data (MicrobiomeAnalyst)
- Curtis Huttenhower (Harvard T.H. Chan School of Public Health) — multi-omics of the gut microbial ecosystem (IBDMDB)
- Huan Sun (The Ohio State University) — rigorous assessment of language agents for data-driven discovery (ScienceAgentBench)
- Sayash Kapoor (Princeton University) — benchmarking and evaluation of AI agents
- Arvind Narayanan (Princeton University) — computational reproducibility agent benchmarks (CORE-Bench)
- Jure Leskovec (Stanford University) — general-purpose biomedical AI agents (Biomni)

Thank you for your consideration.

Sincerely,

Yufeng Zhang^1,2^, Shi Huang^1,2,^\* (corresponding author, shihuang@hku.hk)

^1^ Faculty of Dentistry, The University of Hong Kong, Hong Kong SAR, China

^2^ The University of Hong Kong Shenzhen Institute of Research and Innovation, China

Source code: https://github.com/HuangShiLab/Meta2bAnalyst (MIT). Evidence repository: https://github.com/HuangShiLab/Meta2bAnalyst-paper.
