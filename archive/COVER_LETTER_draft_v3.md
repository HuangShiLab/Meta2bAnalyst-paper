# Cover Letter (draft)

**To:** The Editor, *Briefings in Bioinformatics*

**Subject:** Submission — Meta2bAnalyst: turning papers and study designs
into executable microbiome–metabolome workflows with a benchmarked
reliability layer

Dear Editor,

We submit our manuscript "Meta2bAnalyst: turning papers and study designs
into executable multi-omics workflows with a benchmarked reliability
layer" for consideration as a methods/resource article in *Briefings in
Bioinformatics*.

Multi-omics microbiome analysis remains difficult to transfer across
studies: published Methods sections describe intent in prose, parameters
are named inconsistently, and grouping variables from the original study
routinely have no counterpart in new data. Meta2bAnalyst addresses this
with an open, agent-orchestrated platform whose workflows are acquired
three ways — natural-language planning, paper2agent (a publication PDF's
Methods becomes a confirmed, executed plan on the user's data), and
curated study-type playbooks — all sharing one typed 66-module registry
and one execution contract.

We believe two contributions will interest your readers. First, a
deterministic reliability layer between any plan source and execution
(five-tier entity resolution with ambiguity and data-type guards, one-shot
whitelisted repair, and final refusal when queried data do not exist)
that makes the LLM a replaceable component rather than a trusted source
of identifiers. Second, an honest, fully frozen evaluation: a 50-request
planning-accuracy benchmark on which the production configuration scores
exactly with zero LLM calls against a single-model baseline's macro-F1
0.874 — with the benchmark's in-distribution nature stated in the text
and a held-out protocol proposed; null-calibration simulations for the
new inferential modules (type-I, FDR, permutation nulls, IPTW interval
coverage); and a four-paper reconstruction (49/60 steps; every failure
localized to absent study metadata). The complete benchmark package
(items, reference sets, per-item outputs, aggregates, measured costs) and
all figure/table generation scripts ship with the repository, so every
headline number is recomputable from frozen evidence.

The manuscript is not under consideration elsewhere. All authors have
approved the submission. Portions of the platform code and of this
manuscript's drafting were assisted by large-language-model tools; all
scientific claims, code, and validation results were reviewed and
verified by the authors, who take full responsibility.

Thank you for your consideration.

Source code is available at https://github.com/HuangShiLab/Meta2bAnalyst
(MIT) and the frozen evidence package at
https://github.com/HuangShiLab/Meta2bAnalyst-paper; every headline number
is regenerable from tagged snapshots there.

Sincerely,
Yufeng Zhang^1,2^, Shi Huang^1,2,^* (*corresponding author, shihuang@hku.hk)

^1^ Faculty of Dentistry, The University of Hong Kong, Hong Kong SAR, China
^2^ The University of Hong Kong Shenzhen Institute of Research and Innovation, China
