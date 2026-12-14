p = "/tmp/planner_fix2/planner.py"
s = open(p).read()

def rep(old, new):
    global s
    assert s.count(old) == 1, f"anchor count {s.count(old)}: {old[:80]!r}"
    s = s.replace(old, new)

# (c) phylogeny-aware distances still route to UniFrac
rep('''                "phylogenetic.{0,14}(distance|diversit)", "系统发育.{0,10}(距离|多样性)",''',
    '''                "phylogenetic.{0,14}(distance|diversit)", r"phylogen\\w*.{0,10}distances?",
                "系统发育.{0,10}(距离|多样性)",''')
# (d) annotation / identification phrasings seen in paper-derived requests
rep('''    r"质谱图", r"加合物", r"(构建|建立)\\s*(系统发育|进化)\\s*树", r"系统发育树", r"系统发育信号",''',
    '''    r"质谱图", r"加合物", r"代谢物\\s*(进行)?\\s*鉴定",
    r"(通路|pathway|功能|kegg|metacyc|humann)\\w*\\s*.{0,14}(注释|annotat)",
    r"(构建|建立)\\s*(系统发育|进化)\\s*树", r"系统发育树", r"系统发育信号",''')

# (a) modes for the strong-name test
rep('''def _unmatched_named_analyses(query: str, strong_only: bool = False) -> List[str]:
    """Method-like tokens of ``query`` that no registered vocabulary covers.

    ``strong_only`` restricts the result to names (hyphen compounds, camel-case
    words, long acronyms) and drops bare analysis nouns; used for the
    disclosure note added when at least one module WAS recognised.
    """''',
    '''def _unmatched_named_analyses(query: str, strong_only: bool = False,
                               names_only: bool = False) -> List[str]:
    """Method-like tokens of ``query`` that no registered vocabulary covers.

    ``strong_only`` restricts the result to names (hyphen compounds, camel-case
    words, long acronyms) and drops bare analysis nouns; used for the
    disclosure note added when at least one module WAS recognised.
    ``names_only`` is the stricter set used to REFUSE next to a recognised
    generic module: camel-case names and hyphen compounds whose head (first
    part) is not itself a known name - "OmicsNet", "mapping-depth", but not
    "TMM" (an all-caps acronym that may be a variant of a recognised analysis)
    and not "ComBat-seq" (head "combat" is known).
    """''')
rep('''    for m in _HYPHEN_COMPOUND.finditer(query):
        parts = [g.lower() for g in m.groups() if g]
        data_like = all(p in _GENERIC_PARTS or p.upper() in _DATA_ACRONYMS for p in parts)
        qualifier = (parts[-1] in _QUALIFIER_SUFFIXES
                     and not re.search(r"[a-z][A-Z]", m.group(1))
                     and not re.fullmatch(r"[A-Z0-9]+", m.group(1)))
        if data_like or qualifier or covered(m.start(), m.end()):
            continue
        add(m.group(0))''',
    '''    for m in _HYPHEN_COMPOUND.finditer(query):
        parts = [g.lower() for g in m.groups() if g]
        data_like = all(p in _GENERIC_PARTS or p.upper() in _DATA_ACRONYMS for p in parts)
        qualifier = (parts[-1] in _QUALIFIER_SUFFIXES
                     and not re.search(r"[a-z][A-Z]", m.group(1))
                     and not re.fullmatch(r"[A-Z0-9]+", m.group(1)))
        # a compound whose head is itself a known name ("ComBat-seq") is a
        # variant of something recognised, not an unknown analysis
        head_known = covered(m.start(), m.start() + len(m.group(1)))
        if data_like or qualifier or covered(m.start(), m.end()) or head_known:
            continue
        add(m.group(0))''')
rep('''    for m in _ACRONYM.finditer(query):
        tok = m.group(0)''',
    '''    for m in ([] if names_only else _ACRONYM.finditer(query)):
        tok = m.group(0)''')
rep('''    if not strong_only:
        for m in _ANALYSIS_NOUN.finditer(query):''',
    '''    if not (strong_only or names_only):
        for m in _ANALYSIS_NOUN.finditer(query):''')

# (b) refuse next to generic modules only when no method was named explicitly
rep('''        if detected and not unavailable and not named_unavailable and not any(
                m not in _GENERIC_INTENT_MODULES for m, _ in detected):
            strong = _unmatched_named_analyses(query, strong_only=True)
            if strong:
                return self._unrecognised_analysis_plan(query, strong)
''',
    '''        explicit_hit = any(
            pat and re.search(pat, query.lower())
            for m, _ in detected
            for pat in [_EXPLICIT_MODULE_TERMS.get(m)])
        if (detected and not unavailable and not named_unavailable and not explicit_hit
                and not any(m not in _GENERIC_INTENT_MODULES for m, _ in detected)):
            strong = _unmatched_named_analyses(query, names_only=True)
            if strong:
                return self._unrecognised_analysis_plan(query, strong)
''')

# (e) a named unavailable tool must not block the runnable part of a request
rep('''    "random_forest": r"random.?forest|随机森林", "microbiome_marker": r"marker|标志物|标记物",
}''',
    '''    "random_forest": r"random.?forest|随机森林", "microbiome_marker": r"marker|标志物|标记物",
    # "TMM normalization with edgeR": the named tool is unavailable, the named
    # analysis is not - the runnable part is planned and the tool disclosed
    "normalization": r"\\btmm\\b|\\bcss\\b|\\bclr\\b|\\bilr\\b|raref|normali[sz]|归一化|标准化|稀疏化|稀释",
    "imputation": r"imput|缺失值",
    "batch_correction": r"combat|mmuphin|批次",
    "permanova": r"permanova|adonis|置换.{0,4}方差",
    "unifrac": r"unifrac", "opls_da": r"opls|pls.?da",
}''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-2 refinements applied | parse OK")
