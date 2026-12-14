p = "/tmp/planner_fix2/planner.py"
s = open(p).read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)

# ── M1  coverage: template patterns are intent phrases, not vocabulary ──────
rep(r'''_KNOWN_PATTERNS += [p for spec in UNAVAILABLE_METHODS.values() for p in spec["patterns"]]
_KNOWN_PATTERNS += [p for t in ANALYSIS_TEMPLATES for p in t["patterns"]]
''', r'''_KNOWN_PATTERNS += [p for spec in UNAVAILABLE_METHODS.values() for p in spec["patterns"]]
# Template patterns are deliberately NOT part of the coverage: they are
# long-range intent phrases ("分析.*数据", "run.*analysis") that span whatever
# else the request says, so treating them as vocabulary covered - and hid -
# an unknown method named inside the span ("用 MasterHands 分析代谢组数据").
''')
rep(r'''def _known_spans(q_lower: str) -> List[Tuple[int, int]]:''', r'''#: templates that do model an association; only they vouch for a bare
#: "correlation" in the request (the open-intent auto_analyze template does not)
_CORRELATION_TEMPLATES = frozenset({
    "cross_correlation", "integration_question", "network_analysis",
    "association_question", "procrustes_mantel"})


def _known_spans(q_lower: str) -> List[Tuple[int, int]]:''')
rep(r'''            # a matched template already recognised the association intent
            if m.group(0).lower().startswith("correlation") and template_matched:''',
    r'''            # a correlation-type template already recognised the association
            # intent; any other template ("run ... analysis" is the open-intent
            # auto_analyze) says nothing about a correlation the registry lacks
            if (m.group(0).lower().startswith("correlation")
                    and (template_matched is True
                         or template_matched in _CORRELATION_TEMPLATES)):''')
rep(r'''                               names_only: bool = False,
                               template_matched: bool = False) -> List[str]:''',
    r'''                               names_only: bool = False,
                               template_matched: Union[bool, str] = False) -> List[str]:''')
rep('from typing import Dict, Any, List, Optional, Tuple',
    'from typing import Dict, Any, List, Optional, Tuple, Union')
rep(r'''            unmatched = _unmatched_named_analyses(
                query, template_matched=template is not None)''',
    r'''            unmatched = _unmatched_named_analyses(
                query, template_matched=(template["name"] if template else False))''')

# ── M2  the auto_analyze template is a fallback, never an addition ──────────
rep(r'''        template = _match_template(query)
        detected, unavailable = _detect_modules_from_keywords(query)
''', r'''        template = _match_template(query)
        detected, unavailable = _detect_modules_from_keywords(query)

        # "Run an unsupervised PCA" also matches the open-intent pattern of the
        # auto_analyze template ("run ... analysis"). That template recommends a
        # pipeline for requests that name no module; it is never added to one
        # that does.
        if template is not None and template["name"] == "auto_analyze" and detected:
            template = None
''')

# ── M3  weak abbreviations and statistics notation are not analysis names ───
rep(r'''V3 V4 V5 V6 R1 R2 R3 D1 D2 GG NPRS WGS WXS RAD SEM TEM
''', r'''V3 V4 V5 V6 R1 R2 R3 D1 D2 GG NPRS WGS WXS RAD SEM TEM
FDR SES UVA BVA MVA RSD IQR HOMA CRP WBC RBC HGB ALB GLU VLDL WHR SBP DBP PWV IMT
''')
rep(r'''_DIFF_NOTATION = (r"(?<![a-z])(fold[\s-]?changes?|log2\s*\(?\s*(?:fold|fc)|vips?|fcs?|"
                  r"p[\s-]?values?)(?![a-z])")''',
    r'''_DIFF_NOTATION = (r"(?<![a-z])(fold[\s-]?changes?|log2\s*\(?\s*(?:fold|fc)|vips?|fcs?|"
                  r"p[\s-]?values?|q[\s-]?values?|fdr|benjamini|hochberg|bonferroni)(?![a-z])")''')

# ── M4  metabolite identification means identification from spectra ─────────
rep(r'''    r"(?<!network\s)deconvol", r"metabolite\s+identification", r"identify\s+(the\s+)?metabolites",''',
    r'''    r"(?<!network\s)deconvol", r"metabolite\s+identif",
    r"identif\w*\s+(unknown|putative)\s+(metabolites?|compounds?|structures?)",
    r"(structures?|compounds?)\s+identif",
    r"identif\w*\s+metabolites?\s+(by|from|using|based\s+on|through)\s+"
    r"(ms/ms|tandem|mass|spectral|lc-?ms|gc-?ms|(the|a)\s+database)",''')

# ── M5  vocabulary: contract phrases, and bounded two-word keywords ─────────
rep(r'''    "cross_correlation": ["cross.*correlation", "heatmap", "genus.*metabolite", "菌属.*代谢物"],''',
    r'''    "cross_correlation": ["cross.*correlation", "heatmap", "genus.{0,40}metabolite", "菌属.*代谢物",
    # the registry contract is "Spearman rank correlation between bacterial
    # genera and metabolites": a correlation word together with one microbiome
    # word and one metabolite word, in any order
    r"(?=.*correlat)(?=.*metabolit)(?=.*\b(microbiome|microbial|microbes?|bacteri\w*|taxa|genus|genera|species|fungi|communit\w*)\b)",
    r"(?=.*(?:相关|关联))(?=.*代谢物)(?=.*(?:菌|微生物))"],''')
rep(r'''"rf.*importance", "feature.*importance"''', r'''"rf.{0,30}importance", r"feature[\s\-]{0,2}importance"''')
rep(r'''"microbiome.*ordination"''', r'''"microbiome.{0,30}ordination"''')
rep(r'''"metabolome.*pca", "代谢组.*pca", "代谢物.*主成分", "pca.*metabolome"''',
    r'''"metabolome.{0,30}pca", "代谢组.{0,12}pca", "代谢物.{0,8}主成分", "pca.{0,30}metabolome"''')
rep(r'''"multidimensional.*scaling"''', r'''"multidimensional.{0,12}scaling"''')
rep(r'''"alpha.*diversit"''', r'''"alpha.{0,12}diversit"''')
rep(r'''r"enriched\b.*\b(taxa|bacteri\w*|genera|genus|species|microb\w*)", r"(taxa|bacteri\w*|genera|genus|species|microb\w*)\b.*\b(enriched|depleted)"''',
    r'''r"enriched\b.{0,60}\b(taxa|bacteri\w*|genera|genus|species|microb\w*)", r"(taxa|bacteri\w*|genera|genus|species|microb\w*)\b.{0,60}\b(enriched|depleted)"''')
rep(r'''"metabolome.*marker", "metabolome.*differential"''', r'''"metabolome.{0,30}marker", "metabolome.{0,30}differential"''')
rep(r'''"differential.*metabolite"''', r'''"differential.{0,30}metabolite"''')
rep(r'''"microbiome.*marker", "microbiome.*differential"''', r'''"microbiome.{0,30}marker", "microbiome.{0,30}differential"''')
rep(r'''"differential.*abundance"''', r'''"differential.{0,20}abundance"''')
rep(r'''"biomarker.*discovery", "marker.*discovery"''', r'''"biomarker.{0,20}discovery", "marker.{0,20}discovery"''')
rep(r'''"differential.*marker"''', r'''"differential.{0,30}marker"''')
rep(r'''"diff.*taxa"''', r'''"diff.{0,12}taxa"''')
rep(r'''"通路.*富集", "富集.*通路", "功能.*富集"''', r'''"通路.{0,12}富集", "富集.{0,12}通路", "功能.{0,8}富集"''')
rep(r'''"weighted.*unifrac", "unweighted.*unifrac", "phylogenetic.*distance"''',
    r'''"weighted.{0,20}unifrac", "unweighted.{0,20}unifrac", "phylogenetic.{0,20}distance"''')
rep(r'''"upset": ["upset", "upset.*plot", "intersection.*plot"''', r'''"upset": ["upset", "upset.*plot", "intersection.{0,20}plot"''')
# strain analysis is strain-level PROFILING of a target species (registry),
# not every mention of the word "strain" ("strain diversity")
rep(r'''    "strain_analyzer": [r"\bstrain", r"\bani\b", "strain.*analysis", "菌株"],''',
    r'''    "strain_analyzer": [r"strain[\s-]*level", r"strain.{0,14}(profil|analys|track|identif|deconvol|assign|resolv)",
                        r"strain2bscan", r"\bani\b", "菌株"],''')
# rarefying is a normalization method (registry: "TSS/CSS/CLR/ILR/TMM/Rarefaction");
# the rarefaction module draws rarefaction CURVES
rep(r'''"稀疏化", "rarefy"],''', r'''"稀疏化"],''')
rep(r'''    "normalization": ["normalize", "normalization", "standardize", "标准化", "归一化"],''',
    r'''    "normalization": ["normalize", "normalization", "standardize", "标准化", "归一化", r"\braref(y|ying|ied)\b"],''')
# envfit (registry): multiple-R2 of each metadata variable on the ordination
# coordinates - "correlate the principal coordinates with X"
rep(r'''               "fit.{0,24}environment"],''', r'''               "fit.{0,24}environment",
               r"correlat\w*.{0,40}(principal coordinates?|ordination|pcoa|nmds)",
               r"(principal coordinates?|ordination|pcoa|nmds).{0,40}correlat\w*",
               r"(fit|relate|project)\w*.{0,30}(metadata|environmental|clinical|numeric)\s+(variables?|factors?).{0,30}(ordination|pcoa|nmds|axes)"],''')
# MaAsLin (registry): multivariate association models with covariates
rep(r'''r"adjust\w*.{0,24}(confound|covariat)", r"混杂.{0,6}(因素|变量).{0,16}(调整|校正|控制|纳入)",''',
    r'''r"adjust\w*.{0,24}(confound|covariat)", r"混杂.{0,6}(因素|变量).{0,16}(调整|校正|控制|纳入)",
                 r"(回归|regression)\w*\s*(模型|models?)?.{0,24}(控制|校正|纳入|controlling|adjusting|accounting)",''')
# metabolomics vocabulary of a feature table
rep(r'''    r"metabolom|metabolit|metabonom|lc-?ms|gc-?ms|代谢组|代谢物|血清代谢|粪便代谢|尿代谢|血浆代谢",''',
    r'''    r"metabolom|metabolit|metabonom|lc-?ms|gc-?ms|代谢组|代谢物|血清代谢|粪便代谢|尿代谢|血浆代谢|"
    r"分子特征|molecular\s+(features?|ions?)|质荷比",''')

# ── M6  an explicitly named method outranks purpose phrases ─────────────────
rep(r'''#: modules whose keyword hit expresses a GENERIC intent ("find differential
''', r'''#: keyword patterns that state a purpose, or name the data object an analysis
#: works on, rather than a method ("beta diversity", "sequencing depth", a bare
#: "pathway"). A module reached ONLY through these is incidental to a request
#: that names a method; it is then dropped and disclosed.
_INCIDENTAL_PATTERNS: Dict[str, tuple] = {
    "microbiome_pcoa": (r"ordination", r"beta.*diversit", r"beta 多样性", r"β多样性"),
    "pathway_kegg": (r"pathway", r"kegg", r"通路"),
    "rarefaction": (r"sequencing.*depth", r"测序.*深度"),
}
#: the same for templates: pattern alternatives that state a purpose
_INCIDENTAL_TEMPLATE_ALTERNATIVES: Dict[str, frozenset] = {
    "dimensionality_reduction": frozenset({r"dimension.*reduction", "降维", "维度.*降低"}),
    "pathway_analysis": frozenset({r"pathway", "kegg", "通路", r"functional.*analysis", "功能.*分析"}),
}
#: a request containing any of these has named a method
_METHOD_NAME_TERMS: List[str] = list(_EXPLICIT_MODULE_TERMS.values()) + [
    r"pcoa|principal coordinate", r"\bpca\b|principal component", r"\bnmds\b|non-?metric",
    r"\bt-?sne\b", r"\bumap\b", r"envfit", r"\banosim\b",
]


def _names_a_method(query: str) -> bool:
    return any(re.search(pat, query, re.IGNORECASE) for pat in _METHOD_NAME_TERMS if pat)


def _incidental_modules(query: str, detected: List[Tuple[str, float]]) -> set:
    """Modules reached only through purpose phrases in a method-naming request."""
    if not _names_a_method(query):
        return set()
    q_lower = query.lower()
    out = set()
    for module, _score in detected:
        incidental = _INCIDENTAL_PATTERNS.get(module)
        if not incidental:
            continue
        hits = [kw for kw in MODULE_KEYWORDS.get(module, [])
                if re.search(kw, q_lower, re.IGNORECASE)]
        if hits and all(kw in incidental for kw in hits):
            out.add(module)
    return out


def _incidental_template(query: str, template: Dict[str, Any],
                         detected: List[Tuple[str, float]]) -> bool:
    """True for a template reached only through purpose phrases."""
    if not _names_a_method(query):
        return False
    incidental = _INCIDENTAL_TEMPLATE_ALTERNATIVES.get(template["name"])
    if not incidental:
        return False
    q_lower = query.lower()
    matched = [alt for pat in template["patterns"] for alt in pat.split("|")
               if re.search(alt, q_lower, re.IGNORECASE)]
    if not matched or not all(alt in incidental for alt in matched):
        return False
    # a template step the request names itself keeps the template
    return not ({m for m, _ in detected} & {s["module"] for s in template["steps"]})


def _layer_ruled_out(module: str, data_types: Dict[str, bool]) -> bool:
    """A layer-specific module that the QUERY text rules out (not the session)."""
    spec = get_module_spec(module)
    if spec is None or spec.category == "preprocessing" or module == "data_validator":
        return False
    reqs = spec.input_requirements
    needs_mb = reqs.get("microbiome") == "required"
    needs_met = reqs.get("metabolome") == "required"
    # an integration module needs both layers: naming one does not rule the other out
    if needs_mb and needs_met:
        return False
    return (needs_mb and not data_types["microbiome"]) or (needs_met and not data_types["metabolome"])


#: modules whose keyword hit expresses a GENERIC intent ("find differential
''')
rep(r'''    data_types = _infer_data_type(query)
    skipped_for_data: List[str] = []

    if template:
        # Deep-ish copy: _apply_best_practices writes into params/depends_on and
        # would otherwise mutate ANALYSIS_TEMPLATES for every later request.
        steps_raw = [
            dict(s, params=dict(s.get("params", {})), depends_on=list(s.get("depends_on", [])))
            for s in template["steps"]
        ]''', r'''    data_types = _infer_data_type(query)
    skipped_for_data: List[str] = []

    # A purpose phrase ("to account for sequencing depth", "for dimension
    # reduction") must not add modules to a request that names its method.
    incidental = _incidental_modules(query, detected)
    if incidental:
        detected = [(m, sc) for m, sc in detected if m not in incidental]
        notes.append(
            "Not planned (reached only through a purpose phrase while the request "
            "names a method): " + ", ".join(sorted(incidental))
        )
    if template and _incidental_template(query, template, detected):
        notes.append(
            f"Template {template['name']} not used: it matched only a purpose "
            "phrase, and the request names a method"
        )
        template = None

    if template:
        # The query may scope itself to one omics layer ("species richness",
        # "差异代谢物"); a both-layer template then keeps only the layer named.
        scoped_out = [s["module"] for s in template["steps"]
                      if _layer_ruled_out(s["module"], data_types)]
        skipped_for_data.extend(scoped_out)
        # Deep-ish copy: _apply_best_practices writes into params/depends_on and
        # would otherwise mutate ANALYSIS_TEMPLATES for every later request.
        steps_raw = [
            dict(s, params=dict(s.get("params", {})), depends_on=list(s.get("depends_on", [])))
            for s in template["steps"] if s["module"] not in scoped_out
        ]''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-2 patch5 applied | parse OK")
