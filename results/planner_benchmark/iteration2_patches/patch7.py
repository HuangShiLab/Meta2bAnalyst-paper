p = "/tmp/planner_fix2/planner.py"
s = open(p).read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)

#: withdrawn (measured, 2026-12-14): letting an "explicitly named" sibling survive
#: _SPECIFIC_OVERRIDES ("PCoA and t-SNE", "OPLS-DA ... select differential
#: metabolites") contradicts the development conventions - two development items
#: and two named-method-dominance tests fail - so the dominance rule is unchanged.

# the generic "which taxa are associated with X" pipeline is not an answer to a
# named cross-omics correlation ("菌群与代谢物的Spearman相关分析")
rep(r'''#: a request containing any of these has named a method
_METHOD_NAME_TERMS: List[str] = list(_EXPLICIT_MODULE_TERMS.values()) + [
    r"pcoa|principal coordinate", r"\bpca\b|principal component", r"\bnmds\b|non-?metric",
    r"\bt-?sne\b", r"\bumap\b", r"envfit", r"\banosim\b",
]


def _names_a_method(query: str) -> bool:
    return any(re.search(pat, query, re.IGNORECASE) for pat in _METHOD_NAME_TERMS if pat)
''', r'''#: a request containing any of these has named a method
_METHOD_NAME_TERMS: List[str] = list(_EXPLICIT_MODULE_TERMS.values()) + [
    r"pcoa|principal coordinate", r"\bpca\b|principal component", r"\bnmds\b|non-?metric",
    r"\bt-?sne\b", r"\bumap\b", r"envfit", r"\banosim\b",
]
#: a correlation word together with one microbiome word and one metabolite word
_CROSS_OMICS_CORRELATION = re.compile(
    r"(?=.*correlat)(?=.*metabolit)(?=.*\b(microbiome|microbial|microbes?|bacteri\w*|taxa|genus|genera|"
    r"species|fungi|communit\w*)\b)|(?=.*(相关|关联))(?=.*代谢物)(?=.*(?:菌|微生物))")


def _names_a_method(query: str) -> bool:
    if _CROSS_OMICS_CORRELATION.search(query):
        return True
    return any(re.search(pat, query, re.IGNORECASE) for pat in _METHOD_NAME_TERMS if pat)
''')
rep(r'''    "pathway_analysis": frozenset({r"pathway", "kegg", "通路", r"functional.*analysis", "功能.*分析"}),
}''', r'''    "pathway_analysis": frozenset({r"pathway", "kegg", "通路", r"functional.*analysis", "功能.*分析"}),
    "association_question": frozenset({r"相关", r"关联", r"associated.*with", r"correlated.*with", r"related.*to"}),
}''')
rep(r'''    """True for a template reached only through purpose phrases."""
    if not _names_a_method(query):
        return False
    incidental = _INCIDENTAL_TEMPLATE_ALTERNATIVES.get(template["name"])
    if not incidental:
        return False''', r'''    """True for a template reached only through purpose phrases."""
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
        return False''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-2 patch7 applied | parse OK")
