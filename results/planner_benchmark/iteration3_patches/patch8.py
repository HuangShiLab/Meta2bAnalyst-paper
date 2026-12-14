p = "/tmp/planner_fix3/planner.py"
s = open(p).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)


# ── I3-1  the reads pipeline itself: merging, filtering, tags, clustering ───
rep(r'''    r"(注释|annotat)\w*\s*.{0,20}(humann|metacyc|kegg|funomic)\w*\s*(的)?\s*(功能\s*)?(profiling|通路|pathway|结果|输出|regroup)",
]''', r'''    r"(注释|annotat)\w*\s*.{0,20}(humann|metacyc|kegg|funomic)\w*\s*(的)?\s*(功能\s*)?(profiling|通路|pathway|结果|输出|regroup)",
    # the reads pipeline itself: merging, quality filtering, tags, clustering
    r"paired[- ]end\s+reads", r"read\s+merg", r"merg\w*\s+(the\s+)?(paired[- ]end\s+)?reads",
    r"(raw|clean|effective|valid)\s+tags?\b", r"quality\s+filter", r"(otu|asv)s?\s+cluster",
    r"cluster\w*\s+(the\s+)?(reads|sequences|tags|into)",
    r"(reads|sequences|tags)\s+(were\s+|are\s+)?clustered", r"cluster\w*\s+(into|to)\s+(otus|asvs)",
    r"双端", r"拼接", r"质量过滤", r"质控\s*(流程|过滤|筛选|步骤)", r"(原始|干净|有效|优化)\s*tags?",
    r"操作分类单元", r"(otu|asv)\s*(聚类|簇)", r"聚类\s*(为|成|到)", r"归(为|入)\s*(同一|一个)?\s*(otu|asv)",
]''')

# ── I3-4  normalization vocabulary: rarefying in other words ───────────────
rep(r'''    "normalization": ["normalize", "normalization", "standardize", "标准化", "归一化", r"\braref(y|ying|ied)\b"],''',
    r'''    "normalization": ["normalize", "normalization", "standardize", "标准化", "归一化", r"\braref(y|ying|ied)\b",
                      # resampling to an even depth is the rarefaction method
                      "singleton", "resampl", r"even(ing)?\s+depth", "subsamp"],''')

# ── I3-5  a distance named as the parameter of a test is not an ordination ──
rep(r'''    "microbiome_pcoa": (r"ordination", r"beta.*diversit", r"beta 多样性", r"β多样性"),
    "pathway_kegg": (r"pathway", r"kegg", r"通路"),''', r'''    "microbiome_pcoa": (r"ordination", r"beta.*diversit", r"beta 多样性", r"β多样性",
                        # "Bray-Curtis" is a distance: a parameter of a named test
                        # or fitting, not an ordination of its own
                        "bray", "bray-curtis"),
    "pathway_kegg": (r"pathway", r"kegg", r"通路"),''')

# ── I3-7  procedures no module implements, next to generic modules only ────
rep(r'''#: an all-caps token directly followed by one of these is a data source''', r'''#: procedures no registered module implements and that no vocabulary covers:
#: next to modules reached only generically (alpha diversity, ordination,
#: markers) they mean the plan would silently omit what was asked for
_PROCEDURE_NOUN = re.compile(
    r"(?<![A-Za-z])(?:anova|manova|ancova|chi-?squared?|keystone|sub-?networks?)(?![A-Za-z])|"
    r"方差分析|卡方|关键(?:种|菌|类群|节点)|子网络|核心(?:菌|种)", re.IGNORECASE)
#: a verb that asks for marker discovery; without it "差异代谢物" in a
#: correlation request names the input of the correlation, not an analysis
_DISCOVERY_VERB = re.compile(
    r"筛选|找出|识别|发现|搜(?:索|寻)|鉴定出|鉴定差异|identify|discover|screen|select|find|search|detect",
    re.IGNORECASE)


def _top_level_alternatives(pattern: str) -> List[str]:
    """Alternatives of a pattern outside its groups; a grouped pattern is one unit."""
    if "(" in pattern:
        return [pattern]
    return pattern.split("|")


def _unmatched_procedure_nouns(query: str) -> List[str]:
    """Procedure nouns of ``query`` that no registered vocabulary covers."""
    spans = _known_spans(query.lower())
    out = []
    for m in _PROCEDURE_NOUN.finditer(query):
        if not any(s0 <= m.start() and m.end() <= e0 for s0, e0 in spans):
            out.append(m.group(0))
    return out

#: an all-caps token directly followed by one of these is a data source''')

# module -> the phrases that name it; a class word ("机器学习") does not
rep(r'''#: a request containing any of these has named a method
_METHOD_NAME_TERMS: List[str] = list(_EXPLICIT_MODULE_TERMS.values()) + [
    r"pcoa|principal coordinate", r"\bpca\b|principal component", r"\bnmds\b|non-?metric",
    r"\bt-?sne\b", r"\bumap\b", r"envfit", r"\banosim\b",
]''', r'''#: module -> the phrases that name it (its registry name in other words)
_MODULE_NAME_TERMS: Dict[str, str] = dict(_EXPLICIT_MODULE_TERMS)
_MODULE_NAME_TERMS.update({
    "microbiome_pcoa": r"pcoa|principal coordinate|主坐标",
    "metabolome_pca": r"\bpca\b|principal component|主成分",
    "microbiome_nmds": r"\bnmds\b|non-?metric multidimensional",
    "tsne": r"\bt-?sne\b", "umap": r"\bumap\b", "envfit": r"envfit", "anosim": r"\banosim\b",
    "cross_omics_gbdt": r"gbdt|lightgbm|xgboost|catboost|梯度提升",
    "mantel_test": r"mantel", "procrustes": r"procrustes", "sparse_cca": r"sparse\s*cca|\bscca\b",
    "o2pls": r"o2pls", "rgcca": r"rgcca", "mofa": r"\bmofa\b", "mefisto": r"mefisto",
    "diablo": r"diablo", "mmvec": r"mmvec", "wgcna": r"wgcna", "gbdt_interaction": r"gbdt",
    "cross_correlation": r"cross.{0,3}correlation|交叉相关",
})
#: class words through which a module can be reached without being named
_GENERIC_PHRASES: Dict[str, tuple] = {
    "random_forest": ("机器学习", "classification"),
}


def _explicitly_named(query: str, module: str) -> bool:
    """The request names ``module`` by one of its method names."""
    pat = _MODULE_NAME_TERMS.get(module)
    return bool(pat and re.search(pat, query, re.IGNORECASE))


def _reached_generically(query: str, module: str) -> bool:
    """Every phrase through which the request reaches ``module`` is a class
    word or a purpose phrase, not the module's own name."""
    incidental = _INCIDENTAL_PATTERNS.get(module, ())
    hits = [kw for kw in MODULE_KEYWORDS.get(module, [])
            if re.search(kw, query.lower(), re.IGNORECASE)]
    if not hits:
        return False
    for kw in hits:
        if kw in incidental or kw in _GENERIC_PHRASES.get(module, ()):
            continue
        m = re.search(kw, query, re.IGNORECASE)
        pat = _MODULE_NAME_TERMS.get(module)
        if not (pat and m and re.search(pat, m.group(0), re.IGNORECASE)):
            return False
    return True


#: a request containing any of these has named a method
_METHOD_NAME_TERMS: List[str] = list(_MODULE_NAME_TERMS.values()) + [
    r"raref|稀释|稀疏化",
]''')

# the incidental-template rule, with the marker template added
rep(r'''def _incidental_template(query: str, template: Dict[str, Any],
                         detected: List[Tuple[str, float]]) -> bool:
    """True for a template reached only through purpose phrases."""
    incidental = _INCIDENTAL_TEMPLATE_ALTERNATIVES.get(template["name"])
    if not incidental:
        return False
    # the association template shares its words with ordinary marker requests
    # ("markers associated with disease"); it yields only to a named cross-omics
    # correlation
    if template["name"] == "association_question":
        if not _CROSS_OMICS_CORRELATION.search(query):
            return False
    elif not _names_a_method(query):
        return False
    q_lower = query.lower()
    matched = [alt for pat in template["patterns"] for alt in pat.split("|")
               if re.search(alt, q_lower, re.IGNORECASE)]
    if not matched or not all(alt in incidental for alt in matched):
        return False
    # a template step the request names itself keeps the template
    return not ({m for m, _ in detected} & {s["module"] for s in template["steps"]})''',
    r'''def _incidental_template(query: str, template: Dict[str, Any],
                         detected: List[Tuple[str, float]]) -> bool:
    """True for a template reached only through purpose phrases."""
    name = template["name"]
    cross_omics = bool(_CROSS_OMICS_CORRELATION.search(query))
    not_discovery = not _DISCOVERY_VERB.search(query)
    if name == "marker_discovery":
        # differential features as the INPUT of a correlation ("差异代谢物之间
        # 的相关性") are not a marker-discovery request: only the template's
        # differential alternatives count, and only as purpose phrases
        if not (cross_omics and not_discovery):
            return False
        alternatives = [alt for pat in template["patterns"]
                        for alt in _top_level_alternatives(pat)]
        incidental = frozenset(a for a in alternatives if re.search(r"差异|differential", a))
    else:
        incidental = _INCIDENTAL_TEMPLATE_ALTERNATIVES.get(name)
        if not incidental:
            return False
        # the association template shares its words with ordinary marker requests
        # ("markers associated with disease"); it yields only to a named
        # cross-omics correlation
        if name == "association_question":
            if not cross_omics:
                return False
        elif not _names_a_method(query):
            return False
    q_lower = query.lower()
    matched = [alt for pat in template["patterns"] for alt in _top_level_alternatives(pat)
               if re.search(alt, q_lower, re.IGNORECASE)]
    if not matched or not all(alt in incidental for alt in matched):
        return False
    # a template step the request names itself keeps the template
    return not ({m for m, _ in detected} & {s["module"] for s in template["steps"]})''')

# ── I3-3  an unavailable method AND an unknown analysis: refuse ─────────────
rep(r'''            if not any(_explicit(m) for m, _ in detected):
                return self._unavailable_method_plan(query, named_unavailable)
''', r'''            # ... and an unavailable method next to ANOTHER analysis no
            # registered vocabulary covers: neither can be delivered
            other = _unmatched_named_analyses(query, names_only=True) + _unmatched_procedure_nouns(query)
            if other:
                return self._unrecognised_analysis_plan(query, named_unavailable + other)
            if not any(_explicit(m) for m, _ in detected):
                return self._unavailable_method_plan(query, named_unavailable)
''')
rep(r'''            strong = _unmatched_named_analyses(query, names_only=True)
            if strong:
                return self._unrecognised_analysis_plan(query, strong)''', r'''            strong = (_unmatched_named_analyses(query, names_only=True)
                      or _unmatched_procedure_nouns(query))
            if strong:
                return self._unrecognised_analysis_plan(query, strong)''')

# ── I3-2  a method that cannot run in this session is not replaced ─────────
rep(r'''        if available == "microbiome_only":
            plan.steps = [s for s in plan.steps''', r'''        steps_before = {s.module for s in plan.steps}
        if available == "microbiome_only":
            plan.steps = [s for s in plan.steps''')
rep(r'''            plan.estimated_time = _estimate_time(len(plan.steps))

        logger.info(f"Rule-based plan generated: {len(plan.steps)} steps")''', r'''            # A method the request NAMED was dropped because this session
            # lacks its data. The rest of the plan must then consist of
            # analyses the request also named; a plan made only of modules
            # reached through class words ("机器学习" -> random forest) would
            # silently put a different analysis in its place.
            named_dropped = sorted(m for m in steps_before - {s.module for s in plan.steps}
                                   if _explicitly_named(query, m))
            remaining = [s.module for s in plan.steps
                         if s.module not in {"data_validator", "normalization", "imputation",
                                             "report_generator"}]
            if named_dropped and remaining and all(_reached_generically(query, m) for m in remaining):
                return _clarification_plan(
                    query, unavailable,
                    reason=(
                        f"the method named ({', '.join(named_dropped)}) needs data the "
                        f"session does not have (it provides {available.replace('_only', '')} "
                        f"only), so it was not planned, and it was not replaced by "
                        f"{', '.join(sorted(set(remaining)))}, which the request did not name"
                    ),
                    data_blocker=True,
                )
            plan.estimated_time = _estimate_time(len(plan.steps))

        logger.info(f"Rule-based plan generated: {len(plan.steps)} steps")''')

# ── I3-6  markers as the object of a correlation are not marker discovery ──
rep(r'''    incidental = _incidental_modules(query, detected)
    if incidental:''', r'''    incidental = _incidental_modules(query, detected)
    if (_CROSS_OMICS_CORRELATION.search(query) and not _DISCOVERY_VERB.search(query)
            and any(m in ("microbiome_marker", "metabolome_marker") for m, _ in detected)):
        for module, _score in detected:
            if module not in ("microbiome_marker", "metabolome_marker"):
                continue
            hits = [kw for kw in MODULE_KEYWORDS[module]
                    if re.search(kw, query.lower(), re.IGNORECASE)]
            # "差异代谢物之间的相关性": the differential features are the input
            # of the correlation when nothing asks to find them
            if hits and all(re.search(r"差异|differential", kw, re.IGNORECASE) for kw in hits):
                incidental.add(module)
    if incidental:''')

open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-3 patch8 applied | parse OK")
