# Cover Letter

**To:** The Editor, *Nature Methods*

**Subject:** Submission of an Article — "Benchmark repair of an analysis planner transfers unevenly to unseen studies: blind, run-once tests in a microbiome–metabolome platform"

Dear Editor,

We submit our manuscript for consideration as an Article in *Nature Methods*.

Analysis agents are reported with a score on a benchmark, and the benchmark is usually the one the agent was repaired on. The repair turns the held-out set into a training set, and what the next study will bring is rarely measured. We measured it. Meta2bAnalyst, the open microbiome–metabolome analysis platform we built, has a deterministic rule planner, so its behaviour on a fixed list of requests is a property of a version. That let us evaluate the planner as one evaluates a predictive model: five versions frozen and hashed; six request sets built in isolation from the Methods sections of 28 papers (381 requests, English and Chinese), validated and committed before the first run; the reading fixed in writing before each of the last four sets was run; and one run per version per set.

The result is simple to state and, we think, useful. Each of four repairs raised refusal accuracy on the set it was written from by 21 to 40 percentage points. On sets blind to both versions the same repairs fixed 28%, 21%, 4% and 0% of the refusal failures that were open when they were written. Taken together they did carry: on two sets blind to every version they took the planner from 20 to 28 of 51 supported requests planned exactly and from 64 to 83 of 110 refused. But on one of those two sets they gained a single supported request, because that set contained few of the failures the repairs had removed. Which kind of blind set the next paper will be is not visible in the score on the repair set. A language model given only the module catalogue and the session context, untuned and run once, planned 48 of the 51.

Three features of the record are meant to let a reader check it rather than trust it. The reference answers are the instrument and were written under rules that changed during the study, so every request was labelled again under one written rule by two independent sessions, blind to the first labels and to every planner; the ordering of the repairs did not change. The blinding of every set × version cell is derived by script from the commit histories of the two repositories, and the two cells whose record is incomplete are marked and excluded from the primary reading. And every planner output, label, pre-registration and table generator is in the evidence repository.

The paper also reports, as limits of the platform itself, two results that went against our earlier claims. Plans generated from four papers' Methods sections execute, but on data that are not the paper's the executor silently analyses another variable, only 14 of 161 analyses in those Methods sections are planned with the paper's parameters, and across 455 cross-study probes the entity resolver attached a grouping variable to an unrelated column 38 times and missed a true counterpart 14 times of 22.

We think the work will interest readers who build or use language-model agents for data analysis, microbiome and metabolomics researchers who want to reuse published analyses, and anyone concerned with how agent benchmarks should be conducted. The platform is open (MIT) and every number in the paper is recomputed from frozen evidence by scripts distributed with the manuscript; one of them re-checks 36 groups of quoted figures against their source files on every build.

The manuscript is not under consideration elsewhere, and all authors have approved its submission. The authors declare no competing interests. Development of the platform, the analysis, the blind authoring and labelling sessions and the drafting of the manuscript were assisted by large language models, as documented in the Methods; no language model is an author, and the authors take full responsibility for the content.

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
