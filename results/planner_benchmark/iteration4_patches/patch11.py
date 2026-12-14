p = "/tmp/planner_fix4/planner.py"
s = open(p).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)


# ── sample exclusion on read output: a counting word may precede "samples" ──
rep(r'''    r"(remove|exclude|discard|filter)\w*\s+(the\s+)?(samples?|subjects?|participants?)\b.{0,60}\b(reads?|sequence output|sequencing depth)",''',
    r'''    r"(remove|exclude|discard|filter)\w*\s+.{0,30}\b(samples?|subjects?|participants?)\b.{0,60}\b(reads?|sequence output|sequencing depth)",''')

# ── "DFBETA" is not the beta of "beta diversity" ────────────────────────────
rep(r'''    r"diversity|多样性|richness|丰富度|abundance|丰度|community|群落|alpha|beta", re.IGNORECASE)''',
    r'''    r"diversity|多样性|richness|丰富度|abundance|丰度|community|群落|"
    r"(?<![A-Za-z0-9])(alpha|beta)(?![A-Za-z0-9])", re.IGNORECASE)''')

# ── a rank-sum test on taxa is the marker module's test; on "ASV richness" it
#    is a test of a diversity index, which no module runs ────────────────────
rep(r'''    r"(?=.*\b(taxa|taxon|otus?|asvs?|genus|genera|species|features?)\b)(?=.*\b(wilcoxon|mann-?whitney|rank[- ]sum)\b)",''',
    r'''    # boundaries are written out: the import-time normaliser turns "\b(" into a
    # look-BEHIND, the wrong side for the boundary that closes the group
    r"(?=.*(?<![A-Za-z0-9])(taxa|taxon|otus?|asvs?|genus|genera|species|features?)(?![A-Za-z0-9])(?!\s+(richness|diversity)))(?=.*\b(wilcoxon|mann-?whitney|rank[- ]sum)\b)",''')

# ── 抽平 / 抽稀 are the Chinese for rarefying ────────────────────────────────
rep(r'''r"\btmm\b|\bcss\b|\bclr\b|\bilr\b|raref|normali[sz]|归一化|标准化|稀疏化|稀释",''',
    r'''r"\btmm\b|\bcss\b|\bclr\b|\bilr\b|raref|normali[sz]|归一化|标准化|稀疏化|稀释|抽平|抽稀",''')
rep(r'''                      "中心对数比", "对数比", "摩尔比例", r"molar\s+(proportion|percentage|ratio)",''',
    r'''                      "中心对数比", "对数比", "摩尔比例", r"molar\s+(proportion|percentage|ratio)", "抽平", "抽稀",''')

# ── an incidental phrase is the analysis itself inside these texts ──────────
rep(r'''def _incidental_modules(query: str, detected: List[Tuple[str, float]]) -> set:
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
    return out''', r'''#: text in which an otherwise incidental phrase is the analysis asked for
#: ("进行 Bray-Curtis 相似性分析"), not a parameter of a named test
_INCIDENTAL_EXCEPTIONS: Dict[str, tuple] = {
    "microbiome_pcoa": (r"(bray.?curtis|bray|jaccard)\s*(相似性|距离)?\s*(分析|analysis|指数|index|coefficient)",),
}
#: visualization modules that are incidental when named only inside a purpose
#: clause ("为了在热图中展示 …", "to display … in a heatmap")
_PURPOSE_ONLY: Dict[str, tuple] = {
    "heatmap": (r"为了.{0,24}(热图|heatmap)",
                r"(in order to|so as to|to)\s+(show|display|visuali[sz]e|plot).{0,40}(heatmap|热图)"),
}


def _hit_spans(query: str, hits: List[str]) -> List[Tuple[int, int]]:
    return [(m.start(), m.end()) for kw in hits for m in re.finditer(kw, query, re.IGNORECASE)]


def _spans_inside(inner: List[Tuple[int, int]], outer: List[Tuple[int, int]], every: bool) -> bool:
    if not inner or not outer:
        return False
    test = all if every else any
    return test(any(a <= s and e <= b for a, b in outer) for s, e in inner)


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
        if not hits or not all(kw in incidental for kw in hits):
            continue
        exceptions = _INCIDENTAL_EXCEPTIONS.get(module, ())
        outer = [(m.start(), m.end()) for pat in exceptions
                 for m in re.finditer(pat, query, re.IGNORECASE)]
        if _spans_inside(_hit_spans(query, hits), outer, every=False):
            continue
        out.add(module)
    for module, _score in detected:
        purpose = _PURPOSE_ONLY.get(module)
        if not purpose:
            continue
        hits = [kw for kw in MODULE_KEYWORDS.get(module, [])
                if re.search(kw, q_lower, re.IGNORECASE)]
        outer = [(m.start(), m.end()) for pat in purpose
                 for m in re.finditer(pat, query, re.IGNORECASE)]
        if _spans_inside(_hit_spans(query, hits), outer, every=True):
            out.add(module)
    return out''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-4 patch11 applied | parse OK")
