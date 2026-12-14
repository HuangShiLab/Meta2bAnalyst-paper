# Cover Letter

**To:** The Editor, *Nature Methods*

**Subject:** Submission of an Article — "Meta2bAnalyst: turning published Methods and study designs into executable microbiome–metabolome workflows, with a blind test of its planner"

Dear Editor,

We submit our manuscript for consideration as an Article in *Nature Methods*.

Reusing a published multi-omics analysis on new data means turning a prose Methods section into a correctly parameterized workflow. Meta2bAnalyst is an open platform that does this: 66 registered modules are composed into executable microbiome–metabolome workflows from natural-language requests, from a paper's Methods section (paper2agent), or from curated study-type playbooks, and every plan passes through one deterministic reliability layer that resolves entities against the user's data, repairs naming errors once and refuses when data are absent. Plans reconstructed from four published studies executed 49 of 60 steps on real data, and every other step stopped on a disclosed cause.

The second half of the paper is, we believe, the part your readers will find most useful. We evaluated the platform's natural-language planner the way one evaluates a predictive model: five frozen, hashed planner versions, each run once on five held-out request sets derived from the Methods sections of 24 papers, four of the sets authored by isolated agent sessions and pre-registered before the first run. Each repair raised refusal accuracy by 21 to 40 points on the set that inspired it and by at most four points on the next blind set. The planner we ship refuses 46 of 55 unsupported requests and plans 5 of 15 supported requests exactly when measured blind, against a perfect score on the benchmark it was developed on. We report this gap in full, with every failure, because we think it is the realistic shape of reliability work on analysis agents, and because the protocol that exposed it—freeze and hash, author blind, pre-register, run once—is simple enough to become a reporting standard for this class of tool.

The work will be of interest to readers who build or use LLM-based analysis agents, to microbiome and metabolomics researchers who want to reuse published analyses, and to anyone concerned with how agent benchmarks should be conducted. All code is open (MIT) and every number in the paper is recomputable from frozen evidence distributed with the manuscript; a script re-checks 107 of them against their source files.

The manuscript is not under consideration elsewhere, and all authors have approved its submission. The authors declare no competing interests. Development of the platform, the analysis scripts and the drafting of the manuscript were assisted by large language models, as documented in the Methods; no language model is an author, and the authors take full responsibility for the content.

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

Source code: https://github.com/HuangShiLab/Meta2bAnalyst (MIT). Evidence package: https://github.com/HuangShiLab/Meta2bAnalyst-paper.
