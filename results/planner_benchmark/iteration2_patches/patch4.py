p = "/tmp/planner_fix2/planner.py"
s = open(p).read()

def rep(old, new):
    global s
    assert s.count(old) == 1, f"anchor count {s.count(old)}: {old[:80]!r}"
    s = s.replace(old, new)

# (b) deconvolution is out of contract for spectra, not for SparCC's own
#     "network deconvolution"
rep('''    r"deconvol", r"metabolite\\s+identification", r"identify\\s+(the\\s+)?metabolites",''',
    '''    r"(?<!network\\s)deconvol", r"metabolite\\s+identification", r"identify\\s+(the\\s+)?metabolites",''')
rep('''    r"峰\\s*(对齐|提取|检测|识别)", r"去卷积", r"代谢物\\s*鉴定", r"鉴定\\s*代谢物", r"保留时间",''',
    '''    r"峰\\s*(对齐|提取|检测|识别)", r"(?<!网络\\s)去卷积", r"代谢物\\s*鉴定", r"鉴定\\s*代谢物", r"保留时间",''')
# (c) only tree CONSTRUCTION is out of contract; a tree mentioned as an input
#     ("based on the rooted phylogenetic tree") is served, and the phylogenetic
#     module discloses its simulated dendrogram
rep('''    r"retention\\s+time", r"phylogenetic\\s+tree", r"tree\\s+(building|construction)",''',
    '''    r"retention\\s+time", r"tree\\s+(building|construction)",
    r"(construct|infer|reconstruct|estimat)\\w*\\s+(a\\s+|the\\s+)?(rooted\\s+)?(phylogen\\w*|evolutionary|gene)\\s+tree",''')
rep('''    r"(构建|建立)\\s*(系统发育|进化)\\s*树", r"系统发育树", r"系统发育信号",''',
    '''    r"(构建|建立|重建|推断|生成)\\s*(系统发育|进化)\\s*树", r"系统发育信号",''')
# (d) annotation is out of contract when it is the action on sequences,
#     metabolites or profiling output - not when it says where a table came
#     from ("the SILVA-annotated OTU table")
rep('''    r"annotat\\w*\\s+(the\\s+)?(pathways?|functional\\s+(profile|profiling)|kegg|metacyc|humann)",''',
    '''    r"annotat\\w*\\s+(the\\s+)?(pathways?|functional\\s+(profile|profiling)|kegg|metacyc|humann)",
    r"(pathways?|functional\\s+profiles?)\\s+(was\\s+|were\\s+)?annotated",''')
rep('''    r"注释\\s*.{0,14}(asv|otu|通路|pathway|功能|kegg|metacyc|humann|profiling)", r"profiling\\s*结果",''',
    '''    r"注释\\s*.{0,10}(asv|otu)\\w*\\s*(的)?\\s*(代表)?\\s*序列", r"(做|进行|完成|开展)\\s*.{0,4}注释",
    r"(代谢物|metabolites?)\\w*\\s*(进行|做)?\\s*(的)?\\s*注释",
    r"(注释|annotat)\\w*\\s*.{0,20}(humann|metacyc|kegg|funomic)\\w*\\s*(的)?\\s*(功能\\s*)?(profiling|通路|pathway|结果|输出|regroup)",''')
# (e) notation of differential results ("fold change", "VIP", "P value") names
#     no analysis; it must not be reported as an unrecognised name
rep('''_KNOWN_PATTERNS.append(_OPEN_INTENT.pattern)''',
    '''_KNOWN_PATTERNS.append(_OPEN_INTENT.pattern)
#: notation of differential results, not names of analyses
_DIFF_NOTATION = (r"(?<![a-z])(fold[\\s-]?changes?|log2\\s*\\(?\\s*(?:fold|fc)|vips?|fcs?|"
                  r"p[\\s-]?values?)(?![a-z])")
_KNOWN_PATTERNS.append(_DIFF_NOTATION)''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-2 patch4 applied | parse OK")
