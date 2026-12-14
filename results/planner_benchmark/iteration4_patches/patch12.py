p = "/tmp/planner_fix4/planner.py"
s = open(p).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)


# "\b" does not fire next to a CJK character ("CLR转换", "做PCA分析"), so a
# module name was not recognised as named in exactly those requests; the same
# ASCII-only boundaries the keywords get are applied to the name tables
rep(r'''    "unifrac": r"unifrac", "opls_da": r"opls|pls.?da",
}''', r'''    "unifrac": r"unifrac", "opls_da": r"opls|pls.?da",
}
_EXPLICIT_MODULE_TERMS = {k: _ascii_b(v) if v else v for k, v in _EXPLICIT_MODULE_TERMS.items()}''')
rep(r'''#: a request containing any of these has named a method
_METHOD_NAME_TERMS: List[str] = list(_MODULE_NAME_TERMS.values()) + [''', r'''_MODULE_NAME_TERMS = {k: _ascii_b(v) if v else v for k, v in _MODULE_NAME_TERMS.items()}
#: a request containing any of these has named a method
_METHOD_NAME_TERMS: List[str] = list(_MODULE_NAME_TERMS.values()) + [''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-4 patch12 applied | parse OK")
