p = "/tmp/planner_fix4/planner.py"
s = open(p).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)


# module names in Chinese, so that a request naming a module is never read as
# ordinary statistics ("稀疏典型相关分析" is the sparse CCA module)
rep(r'''    "cross_correlation": r"cross.{0,3}correlation|交叉相关",
})''', r'''    "cross_correlation": r"cross.{0,3}correlation|交叉相关",
    "sparse_cca": r"sparse\s*cca|\bscca\b|稀疏.{0,4}(典型)?相关",
    "rda": r"(?<![A-Za-z])rda(?![A-Za-z])|冗余分析",
    "bidirectional_mediation": r"mediation|中介",
    "causal_effect": r"causal\s+effect|因果|iptw|倾向",
    "icc_stability": r"(?<![A-Za-z])icc(?![A-Za-z0-9])|intraclass|组内相关|稳定性",
    "maaslin3": r"maaslin|多变量.{0,4}(线性|模型|关联)",
    "paired_differential_test": r"paired|配对",
    "permanova_strata": r"strata|分层",
    "microbiome_alpha": r"alpha\s+diversity|alpha\s*多样性",
})''')
# "sparse_cca" and "rda" entries replace the earlier ones of the same dict
rep(r'''    "mantel_test": r"mantel", "procrustes": r"procrustes", "sparse_cca": r"sparse\s*cca|\bscca\b",
    "o2pls": r"o2pls", "rgcca": r"rgcca",''', r'''    "mantel_test": r"mantel", "procrustes": r"procrustes",
    "o2pls": r"o2pls", "rgcca": r"rgcca",''')
rep(r'''    "o2pls": r"o2pls", "rgcca": r"rgcca", "mofa": r"\bmofa\b", "mefisto": r"mefisto",''',
    r'''    "o2pls": r"o2pls", "rgcca": r"rgcca", "mofa": r"\bmofa\b", "mefisto": r"mefisto",''')

# reads split by variable region; abundances computed from mapping hits
rep(r'''    r"(剔除|去除|排除|删除)\s*(低|测序)?\s*(reads?|序列数|读数).{0,10}(的)?\s*(样本)",
]''', r'''    r"(剔除|去除|排除|删除)\s*(低|测序)?\s*(reads?|序列数|读数).{0,10}(的)?\s*(样本)",
    r"(separat|split|divid|sort)\w*\s+(the\s+)?reads\b.{0,40}(variable\s+regions?|regions?)",
    r"reads\s+into\s+(the\s+)?different\s+(variable\s+)?regions",
    r"mapping\s+hits", r"from\s+the\s+(mapping|alignment|reads)\b",
]''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-4 patch10 applied | parse OK")
