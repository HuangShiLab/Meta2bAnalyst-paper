"""Build the numbered manuscript from the tokened source and check its limits.

The editing master is manuscript/meta2banalyst_manuscript.md. It cites with
[[key]] or [[key1,key2]] tokens and carries three placeholders; this script

  - numbers references in order of first appearance (Nature style),
  - fills {{REFERENCES}}, {{TABLE1}} (results/table1_plan_sources.md, the four
    plan sources) and {{E2E_SENTENCE}} (results/e2e_summary.json),
  - fills every number placeholder {{N:path}} from results/paper_numbers.json
    (scripts/paper_numbers.py) and every {{T:key}} with the number of the
    Supplementary table of that key (results/si_table_numbers.json); a path
    that does not exist stops the build; every resolved placeholder is recorded
    in results/number_placeholders.json with its value,
  - writes manuscript/meta2banalyst_manuscript_numbered.md,
  - fails if the abstract exceeds 150 words, if the main text (Introduction to
    the end of the Discussion) exceeds the limit, if a citation key is unknown
    or if any token is left unresolved; verified references that the text does
    not cite are left out of the list.

Reference entries below were verified one by one against the publisher or
index record (2026-12-05 for the original list, 2026-12-14 for four,
2026-12-17 for two).

Usage:  python3 scripts/build_manuscript.py [--max-main-words 5000]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "manuscript" / "meta2banalyst_manuscript.md"
DST = ROOT / "manuscript" / "meta2banalyst_manuscript_numbered.md"

REFERENCES = {
    "lloydprice2019": "Lloyd-Price, J. et al. Multi-omics of the gut microbial ecosystem in inflammatory bowel diseases. Nature 569, 655–662 (2019).",
    "zhou2019": "Zhou, W. et al. Longitudinal multi-omics of host–microbe dynamics in prediabetes. Nature 576, 663–670 (2019).",
    "afgan2018": "Afgan, E. et al. The Galaxy platform for accessible, reproducible and collaborative biomedical analyses. Nucleic Acids Res. 46, W537–W544 (2018).",
    "ewels2020": "Ewels, P. A. et al. The nf-core framework for community-curated bioinformatics pipelines. Nat. Biotechnol. 38, 276–278 (2020).",
    "bolyen2019": "Bolyen, E. et al. Reproducible, interactive, scalable and extensible microbiome data science using QIIME 2. Nat. Biotechnol. 37, 852–857 (2019).",
    "dhariwal2017": "Dhariwal, A. et al. MicrobiomeAnalyst: a web-based tool for comprehensive statistical, visual and meta-analysis of microbiome data. Nucleic Acids Res. 45, W180–W188 (2017).",
    "huangk2026": "Huang, K. et al. Autonomous biomedical research with an artificial intelligence agent. Science 393, eadz4351 (2026).",
    "chen2025": "Chen, Z. et al. ScienceAgentBench: toward rigorous assessment of language agents for data-driven scientific discovery. In Proc. 13th International Conference on Learning Representations (ICLR 2025).",
    "siegel2024": "Siegel, Z. S., Kapoor, S., Nadgir, N., Stroebl, B. & Narayanan, A. CORE-Bench: fostering the credibility of published research through a computational reproducibility agent benchmark. Preprint at https://doi.org/10.48550/arXiv.2409.11363 (2024).",
    "bekbergenova2026": "Bekbergenova, M. et al. MetaboT: an LLM-based multi-agent framework for interactive analysis of mass spectrometry metabolomics knowledge graphs. J. Cheminform. 18, 146 (2026).",
    "huang2021": "Huang, S. et al. Longitudinal multi-omics and microbiome meta-analysis identify an asymptomatic gingival state that links gingivitis, periodontitis, and aging. mBio 12, e03281-20 (2021).",
    "shibl2025": "Shibl, A. et al. Integrative multi-omic analysis reveals oral microbiome–metabolome signatures of obesity. bioRxiv 2025.06.22.659458 (2025).",
    "sun2022": "Sun, Z. et al. Species-resolved sequencing of low-biomass or degraded microbiomes using 2bRAD-M. Genome Biol. 23, 36 (2022).",
    "liao2023": "Liao, H., Ji, Y. & Sun, Y. High-resolution strain-level microbiome composition analysis from short reads. Microbiome 11, 183 (2023).",
    "thomas2019": "Thomas, A. M. et al. Metagenomic analysis of colorectal cancer datasets identifies cross-cohort microbial diagnostic signatures and a link with choline degradation. Nat. Med. 25, 667–678 (2019).",
    "recht2019": "Recht, B., Roelofs, R., Schmidt, L. & Shankar, V. Do ImageNet classifiers generalize to ImageNet? In Proc. 36th International Conference on Machine Learning, PMLR 97, 5389–5400 (2019).",
    "cole2008": "Cole, S. R. & Hernán, M. A. Constructing inverse probability weights for marginal structural models. Am. J. Epidemiol. 168, 656–664 (2008).",
    "pelto2026": "Pelto, J., Auranen, K., Kujala, J. V. & Lahti, L. DiPPER: a Bayesian approach to differential prevalence analysis with applications in microbiome studies. Preprint at https://doi.org/10.48550/arXiv.2602.05938 (2026).",
    "wishart2022": "Wishart, D. S. et al. HMDB 5.0: the Human Metabolome Database for 2022. Nucleic Acids Res. 50, D622–D631 (2022).",
    "noecker2022": "Noecker, C., Chiu, H.-C., McNally, C. P. & Borenstein, E. MIMOSA2: a metabolic network-based tool for inferring mechanism-supported relationships in microbiome-metabolome data. Bioinformatics 38, 1615–1616 (2022).",
    "zhang2026": "Zhang, J. et al. Cross-body site microbial interactions influence the human plasma metabolome. Microbiome (2026). doi:10.1186/s40168-026-02405-w",
    "gao2026": "Gao, S. et al. Oral microbiome modulation mitigates hyperglycemia exacerbation in gestational diabetes mellitus. Nat. Commun. (2026). doi:10.1038/s41467-026-74917-w",
    "nickols2026": "Nickols, W. A. et al. MaAsLin 3: refining and extending generalized multivariable linear models for meta-omic association discovery. Nat. Methods 23, 554–564 (2026).",
    "aitchison1982": "Aitchison, J. The statistical analysis of compositional data. J. R. Stat. Soc. B 44, 139–160 (1982).",
    "fernandes2014": "Fernandes, A. D. et al. Unifying the analysis of high-throughput sequencing datasets: characterizing RNA-seq, 16S rRNA gene sequencing and selective growth experiments by compositional data analysis. Microbiome 2, 15 (2014).",
    "robinson2010": "Robinson, M. D. & Oshlack, A. A scaling normalization method for differential expression analysis of RNA-seq data. Genome Biol. 11, R25 (2010).",
    "lozupone2005": "Lozupone, C. & Knight, R. UniFrac: a new phylogenetic method for comparing microbial communities. Appl. Environ. Microbiol. 71, 8228–8235 (2005).",
    "paulson2013": "Paulson, J. N., Stine, O. C., Bravo, H. C. & Pop, M. Differential abundance analysis for microbial marker-gene surveys. PLoS Comput. Biol. 9, e1003531 (2013).",
    "lin2020": "Lin, H. & Peddada, S. D. Analysis of compositions of microbiomes with bias correction. Nat. Commun. 11, 5266 (2020).",
    "argelaguet2020": "Argelaguet, R. et al. MOFA+: a statistical framework for comprehensive integration of multi-modal single-cell data. Genome Biol. 21, 111 (2020).",
    "velten2022": "Velten, B. et al. Identifying temporal and spatial patterns of variation from multimodal data using MEFISTO. Nat. Methods 19, 171–178 (2022).",
    "rohart2017": "Rohart, F., Gautier, B., Singh, A. & Lê Cao, K.-A. mixOmics: an R package for 'omics feature selection and multiple data integration. PLoS Comput. Biol. 13, e1005752 (2017).",
    "ghazi2022": "Ghazi, A. R. et al. High-sensitivity pattern discovery in large, paired multiomic datasets. Bioinformatics 38, i378–i385 (2022).",
    "morton2019": "Morton, J. T. et al. Learning representations of microbe–metabolite interactions. Nat. Methods 16, 1306–1314 (2019).",
    "zhang2020": "Zhang, Y., Parmigiani, G. & Johnson, W. E. ComBat-seq: batch effect adjustment for RNA-seq count data. NAR Genomics Bioinform. 2, lqaa078 (2020).",
    "ma2022": "Ma, S. et al. Population structure discovery in meta-analyzed microbial communities and inflammatory bowel disease using MMUPHin. Genome Biol. 23, 208 (2022).",
    "kanehisa2000": "Kanehisa, M. & Goto, S. KEGG: Kyoto Encyclopedia of Genes and Genomes. Nucleic Acids Res. 28, 27–30 (2000).",
    "anderson2001": "Anderson, M. J. A new method for non-parametric multivariate analysis of variance. Austral Ecol. 26, 32–46 (2001).",
    "love2014": "Love, M. I., Huber, W. & Anders, S. Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. Genome Biol. 15, 550 (2014).",
    "glm47": "Zhipu AI. GLM-4.7 large language model. https://open.bigmodel.cn (accessed 1 December 2026).",
    "miao2025": "Miao, J., Davis, J. R., Zhang, Y., Pritchard, J. K. & Zou, J. Reimagining research papers as interactive and reliable AI agents. Nature 658, 1272–1280 (2026).",
    "vegan": "Oksanen, J. et al. vegan: Community Ecology Package. R package version 2.7-8 (2024). https://CRAN.R-project.org/package=vegan",
    "witten2009": "Witten, D. M., Tibshirani, R. & Hastie, T. A penalized matrix decomposition, with applications to sparse principal components and canonical correlation analysis. Biostatistics 10, 515–534 (2009).",
    "kurtz2015": "Kurtz, Z. D., Müller, C. L., Miraldi, E. R., Littman, D. R., Blaser, M. J. & Bonneau, R. A. Sparse and compositionally robust inference of microbial ecological networks. PLoS Comput. Biol. 11, e1004226 (2015).",
    "shen2009": "Shen, R., Olshen, A. B. & Ladanyi, M. Integrative clustering of multiple genomic data types using a joint latent variable model with application to survival prediction. Bioinformatics 25, 2906–2912 (2009).",
    "wang2014": "Wang, B., Mezlini, A. M., Demir, F., Fiume, M., Tu, Z., Brudno, M., Haibe-Kains, B. & Goldenberg, A. Similarity network fusion for aggregating data types on a genomic scale. Nat. Methods 11, 333–337 (2014).",
    "trygg2002": "Trygg, J. & Wold, S. Orthogonal projections to latent structures (O-PLS). J. Chemom. 16, 119–128 (2002).",
    "legendre2000": "Legendre, P. Comparison of permutation methods for the partial correlation and partial Mantel tests. J. Stat. Comput. Simul. 67, 37–73 (2000).",
    "peresneto2001": "Peres-Neto, P. R. & Jackson, D. A. How well do multivariate data sets match? The advantages of a Procrustean superimposition approach over the Mantel test. Oecologia 129, 169–178 (2001).",
    "tenenhaus2011": "Tenenhaus, A. & Tenenhaus, M. Regularized generalized canonical correlation analysis: a framework for sequential multiblock component methods. Psychometrika 76, 257–284 (2011).",
    "lu2023": "Lu, Y., Zhou, G., Ewald, J., Pang, Z., Shiri, T. & Xia, J. MicrobiomeAnalyst 2.0: comprehensive statistical, functional and integrative analysis of microbiome data. Nucleic Acids Res. 51, W310–W318 (2023).",
    "kapoor2024": "Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N. & Narayanan, A. AI agents that matter. Preprint at https://doi.org/10.48550/arXiv.2407.01502 (2024).",
    "zhu2025": "Zhu, Y. et al. Establishing best practices for building rigorous agentic benchmarks. Preprint at https://doi.org/10.48550/arXiv.2507.02825 (2025).",
    # v9
    "muller2026": "Muller, E., Bamberger, T. & Borenstein, E. Navigating multi-omic integration methods for human microbiome research. Nat. Microbiol. 11, 1153–1167 (2026).",
    "fromentin2022": "Fromentin, S. et al. Microbiome and metabolome features of the cardiometabolic disease spectrum. Nat. Med. 28, 303–314 (2022).",
}


def words(text: str) -> int:
    """Word count as a journal would count it: whitespace-separated tokens."""
    return len([w for w in re.split(r"\s+", text.strip()) if w])


def plain(md: str) -> str:
    """Markdown without syntax that is not text."""
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", "", md)      # images
    t = re.sub(r"\[\[([^\]]*)\]\]", lambda m: " ".join(m.group(1).split(",")), t)  # citation tokens
    t = re.sub(r"\^([^^]*)\^", r"\1", t)                          # superscript
    t = re.sub(r"[#*_`|>]", " ", t)
    t = re.sub(r"\[([^\]]*)\]\([^\)]*\)", r"\1", t)              # links
    return t


WORDS = {0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
         11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen",
         19: "nineteen", 20: "twenty"}


def lookup(d, path: str):
    for k in path.split("."):
        d = d[int(k)] if isinstance(d, list) else d[k]
    return d


def fmt(val, f: str) -> str:
    if f == "":
        return str(val)
    if f == "w":
        return WORDS.get(val, str(val))
    if f == "+d":
        return f"{val:+.0f}" if isinstance(val, float) else f"{val:+d}".replace("-", "−")
    if f == "+p1":                   # signed, one decimal: a point estimate printed beside a one-decimal interval
        return f"{val:+.1f}"
    if f == "p1":
        return f"{val:.1f}"
    if f == "pct":
        return f"{round(val)}%"
    if f == "of":                     # [k, n] -> "k of n"
        return f"{val[0]} of {val[1]}"
    if f == "ofw":                    # [k, n] -> "k of n" with the count in words
        return f"{WORDS.get(val[0], val[0])} of {val[1]}"
    if f == "join":                   # list of strings -> "a, b and c"
        return val[0] if len(val) == 1 else ", ".join(val[:-1]) + " and " + val[-1]
    if f == "signed":                 # list of ints -> "+9 and −1"
        return fmt(["%+d" % x for x in val], "join").replace("-", "−")
    if f == "ci":                     # [lo, hi] in points -> "+2.9 to +28.6"
        return f"{val[0]:+.1f} to {val[1]:+.1f}".replace("-", "−")
    if f == "short":                  # a commit hash -> its first seven characters
        return str(val)[:7]
    if f == "pct1":                   # list of floats in percent -> "32.7% and 11.7%"
        return " and ".join(f"{x:.1f}%" for x in val)
    if f == "comm":                   # an integer with its thousands separator -> "5,996"
        return f"{int(val):,}"
    if f == "f2":                     # two decimals -> "0.10"
        return f"{float(val):.2f}"
    if f == "joinint":                # list of ints -> "40, 35, 30 and 21"
        return fmt([str(int(x)) for x in val], "join")
    if f == "pcts":                   # list of percents -> "28%, 21%, 4% and 0%"; floats keep one decimal (29.2%, 25.3%, 2.5% and 5.1%)
        return fmt([f"{round(x)}%" if float(x).is_integer() else f"{x:.1f}%" for x in val], "join")
    raise SystemExit(f"unknown number format {f!r}")


def fill_numbers(src: str, record_path: Path = ROOT / "results" / "number_placeholders.json") -> tuple[str, list]:
    N = json.loads((ROOT / "results" / "paper_numbers.json").read_text())
    T = json.loads((ROOT / "results" / "si_table_numbers.json").read_text())
    record = []

    def one(m):
        kind, path, f = m.group(1), m.group(2), m.group(3) or ""
        val = lookup(N, path) if kind == "N" else T[path]
        text = fmt(val, f) if kind == "N" else str(val)
        record.append({"placeholder": m.group(0), "value": val, "text": text})
        return text

    out = re.sub(r"\{\{([NT]):([^}|]+)(?:\|([a-z0-9+]+))?\}\}", one, src)
    record_path.write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n")
    return out, record


def fill_si_numbers() -> int:
    """The Supplementary Information may carry {{N:...}} placeholders (its Supplementary Methods
    took over the detailed protocols of the planner evaluation); they are filled from the same file."""
    path = ROOT / "manuscript" / "SUPPLEMENTARY_INFORMATION.md"
    si, record = fill_numbers(path.read_text(), ROOT / "results" / "si_number_placeholders.json")
    if re.search(r"\{\{|\{N:", si):
        sys.exit("unresolved token left in the Supplementary Information")
    path.write_text(si)
    return len(record)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-main-words", type=int, default=3000, help="Nature Methods guideline for an Article; the hard ceiling is --ceiling-main-words")
    ap.add_argument("--ceiling-main-words", type=int, default=5000, help="allowed with editorial discretion")
    a = ap.parse_args()
    src = SRC.read_text()

    # ── placeholders ─────────────────────────────────────────────────────
    table1 = (ROOT / "results" / "table1_plan_sources.md").read_text().strip()   # v9: plan sources (the versions-x-sets table is in the SI)
    e2e = json.loads((ROOT / "results" / "e2e_summary.json").read_text())
    e2e_sentence = e2e["sentence"]
    assert e2e["passed"] + e2e["failed"] + e2e["skipped"] == e2e["total"]
    fills = {"{{TABLE1}}": table1, "{{E2E_SENTENCE}}": e2e_sentence}
    for k, v in fills.items():
        assert k in src or k != "{{TABLE1}}", f"{k} missing from the source"
        src = src.replace(k, v)

    # ── every number from the computed file ────────────────────────────
    src, record = fill_numbers(src)
    print(f"{len(record)} number placeholders filled from results/paper_numbers.json")
    print(f"{fill_si_numbers()} number placeholders filled in the Supplementary Information")

    # ── references in order of first appearance ─────────────────────────
    order: list = []
    for m in re.finditer(r"\[\[([^\]]+)\]\]", src):
        for key in m.group(1).split(","):
            key = key.strip()
            if key not in REFERENCES:
                sys.exit(f"unknown citation key: {key}")
            if key not in order:
                order.append(key)
    unused = sorted(set(REFERENCES) - set(order))
    if unused:
        print("verified but not cited in this version (left out):", unused)
    num = {k: i + 1 for i, k in enumerate(order)}
    if len(order) > 50:
        sys.exit(f"{len(order)} references; Nature Methods allows 50")

    def cite(m):
        nums = sorted(num[k.strip()] for k in m.group(1).split(","))
        return "^" + ",".join(str(n) for n in nums) + "^"

    out = re.sub(r"\[\[([^\]]+)\]\]", cite, src)
    reflines = [f"{i + 1}. {REFERENCES[k]}" for i, k in enumerate(order)]
    assert "{{REFERENCES}}" in out
    out = out.replace("{{REFERENCES}}", "\n".join(reflines))
    if re.search(r"\{\{|\[\[", out):
        sys.exit("unresolved token left in the manuscript")

    # ── limits ───────────────────────────────────────────────────────────
    def section(text, start, end):
        i = text.index(start)
        j = text.index(end, i + 1)
        return text[i + len(start):j]

    abstract = section(out, "# Abstract\n", "\n# ")
    intro = section(out, "# Introduction\n", "\n# Results")
    results = section(out, "# Results\n", "\n# Discussion")
    discussion = section(out, "# Discussion\n", "\n# Methods")
    methods = section(out, "# Methods\n", "\n# Declarations")
    n_abs, n_intro, n_res, n_dis = (words(plain(x)) for x in (abstract, intro, results, discussion))
    n_main = n_intro + n_res + n_dis
    n_meth = words(plain(methods))
    print(f"abstract {n_abs} words (limit 150)")
    print(f"main text {n_main} words: introduction {n_intro}, results {n_res}, discussion {n_dis} "
          f"(guideline {a.max_main_words}; hard ceiling {a.ceiling_main_words})")
    print(f"methods {n_meth} words; references {len(order)}")
    # Nature Methods: the Introduction has no heading; the marker stays in the source for the section counts
    out = out.replace("\n# Introduction\n", "\n")
    DST.write_text(out)
    print("wrote", DST.relative_to(ROOT))
    problems = []
    if n_abs > 150:
        problems.append(f"abstract has {n_abs} words")
    if n_main > a.ceiling_main_words:
        problems.append(f"main text has {n_main} words")
    elif n_main > a.max_main_words:
        print(f"NOTE: main text is {n_main - a.max_main_words} words above the {a.max_main_words}-word guideline")
    for p in problems:
        print("LIMIT EXCEEDED:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
