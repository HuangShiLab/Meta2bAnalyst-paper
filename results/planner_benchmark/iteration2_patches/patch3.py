p = "/tmp/planner_fix2/planner.py"
s = open(p).read()

def rep(old, new):
    global s
    assert s.count(old) == 1, f"anchor count {s.count(old)}: {old[:80]!r}"
    s = s.replace(old, new)

# (f) a named statistical test is a parameter of the recognised analysis,
#     not an unknown analysis ("Kruskal-Wallis test on alpha diversity")
rep('''_CAMEL_WORD = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]*[a-z][A-Z][A-Za-z0-9]*(?![A-Za-z0-9])")''',
    '''_CAMEL_WORD = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]*[a-z][A-Z][A-Za-z0-9]*(?![A-Za-z0-9])")
#: a compound directly followed by a test word names a statistical test
_NAMED_TEST = re.compile(r"\\s{0,3}(检验|测试|tests?\\b|test\\)|ANOVA|方差分析|corrections?\\b|校正)", re.IGNORECASE)''')
rep('''        if data_like or qualifier or covered(m.start(), m.end()) or head_known:
            continue
        add(m.group(0))''',
    '''        if (data_like or qualifier or covered(m.start(), m.end()) or head_known
                or _NAMED_TEST.match(query, m.end())):
            continue
        add(m.group(0))''')

# (g) "correlation" is an analysis noun only when no template recognised the
#     association intent
rep('''    if not (strong_only or names_only):
        for m in _ANALYSIS_NOUN.finditer(query):
            if not covered(m.start(), m.end()):
                add(m.group(0))
    return found''',
    '''    if not (strong_only or names_only):
        for m in _ANALYSIS_NOUN.finditer(query):
            # a matched template already recognised the association intent
            if m.group(0).lower().startswith("correlation") and template_matched:
                continue
            if not covered(m.start(), m.end()):
                add(m.group(0))
    return found''')
rep('''def _unmatched_named_analyses(query: str, strong_only: bool = False,
                               names_only: bool = False) -> List[str]:''',
    '''def _unmatched_named_analyses(query: str, strong_only: bool = False,
                               names_only: bool = False,
                               template_matched: bool = False) -> List[str]:''')
rep('''        if not detected and not unavailable and not named_unavailable:
            unmatched = _unmatched_named_analyses(query)
            if unmatched:''',
    '''        if not detected and not unavailable and not named_unavailable:
            unmatched = _unmatched_named_analyses(
                query, template_matched=template is not None)
            if unmatched:''')

# (h) withdrawn: 'Strain-level profiling' is a parity probe fixed before any result was
#     seen and must keep routing to the strain module.
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-2 patch3 applied | parse OK")
