"""Iteration 2: mechanism-level, motivated by the non-transfer of iteration 1
to blind set B. (T1) over-broad keywords tightened; (T2) input-contract guard;
(T3) strong unrecognised tool names refuse when only generic modules were
recognised; (T4) bare 'correlation' is an analysis noun."""
p = "/tmp/planner_fix2/planner.py"
s = open(p).read()

def rep(old, new):
    global s
    assert s.count(old) == 1, f"anchor count {s.count(old)}: {old[:80]!r}"
    s = s.replace(old, new)

# ── T1  tighten over-broad keywords introduced in iteration 1 ──────────
rep('''    "unifrac": ["unifrac", "weighted.*unifrac", "unweighted.*unifrac", "phylogenetic.*distance",
                "phylogen", "系统发育", "faith.?s??.?pd", r"\\bs-?pd\\b"],''',
    '''    # bare "phylogenetic"/"系统发育" routed tree building and phylogenetic-
    # signal requests here (blind set B); only distances and diversity do
    "unifrac": ["unifrac", "weighted.*unifrac", "unweighted.*unifrac", "phylogenetic.*distance",
                "phylogenetic.{0,14}(distance|diversit)", "系统发育.{0,10}(距离|多样性)",
                "faith", r"\\bs-?pd\\b"],''')
rep('''                 "协变量", "covariat", "confound", r"adjust\\w*.{0,24}\\bfor\\b",
                 r"控制.{0,30}(协变量|混杂)", r"linear.{0,3}models?", r"\\blimma\\b", "多变量.{0,4}(线性|模型|关联)",''',
    '''                 "协变量", "covariat", r"adjust\\w*.{0,24}\\bfor\\b",
                 r"adjust\\w*.{0,24}(confound|covariat)", r"混杂.{0,6}(因素|变量).{0,16}(调整|校正|控制|纳入)",
                 r"linear.{0,3}models?", r"\\blimma\\b", "多变量.{0,4}(线性|模型|关联)",''')
rep('"procrustes": ["procrustes", "对齐", "alignment"],',
    '# bare "alignment"/"对齐" routed read alignment and MS peak alignment here\n'
    '    "procrustes": ["procrustes", "排序.{0,6}对齐", "ordination.{0,16}alignment"],')

# ── T2 + T3: guards ────────────────────────────────────────────────────
GUARD = r'''

#: Requests whose object is something this platform never starts from. The
#: platform analyses abundance tables (features x samples): it does not process
#: raw sequencing reads or raw mass spectra, assemble metagenomes, build
#: phylogenetic trees, identify metabolites, or annotate profiling output. A
#: request of that kind must be refused even when an incidental word in a long
#: sentence ("通路", "对齐", "差异") happens to match a module keyword.
_UPSTREAM_PATTERNS = [
    r"raw\s+(sequencing\s+)?reads", r"clean\s+reads", r"\bfastq", r"demultipl",
    r"trimm?(ing|med)?\s+(the\s+)?(reads|adapters?)", r"adapter\s+removal", r"denois",
    r"chimera", r"host\s+(removal|decontaminat)", r"(map|align)(ped|ing)?\s+(the\s+)?reads",
    r"reads\s+to\s+(the\s+)?(its\s+)?(reference|genome|database)", r"read\s+(qc|quality)",
    r"quality\s*[- ]filter", r"(genome|metagenome|transcriptome)\s+assembly",
    r"assembl\w*\s+(the\s+)?(genome|metagenome|contigs|reads)", r"\bbinning\b", r"\bMAGs?\b",
    r"taxonomic\s+assignment", r"assign\w*\s+taxonomy", r"raw\s+(ms|mass|spectra)",
    r"(ms/ms|ms\\ms|tandem\s+ms)\s+spectra", r"peak\s+(alignment|picking|detection|extraction)",
    r"deconvol", r"metabolite\s+identification", r"identify\s+(the\s+)?metabolites",
    r"retention\s+time", r"phylogenetic\s+tree", r"tree\s+(building|construction)",
    r"build\w*\s+(a\s+)?(phylogenetic\s+)?tree", r"phylogenetic\s+signal",
    r"hypervariable\s+regions?", r"copy\s+numbers?", r"spike-?in",
    r"annotat\w*\s+(the\s+)?(pathways?|functional\s+(profile|profiling)|kegg|metacyc|humann)",
    r"(regroup|humann_regroup)",
    r"原始\s*(reads|数据|测序|质谱|下机|fastq)", r"测序\s*(数据|reads|原始)", r"去噪", r"嵌合", r"接头",
    r"质控.{0,6}(reads|序列)", r"比对到参考", r"参考基因组", r"参考序列数据库", r"基因组\s*组装",
    r"峰\s*(对齐|提取|检测|识别)", r"去卷积", r"代谢物\s*鉴定", r"鉴定\s*代谢物", r"保留时间",
    r"质谱图", r"加合物", r"(构建|建立)\s*(系统发育|进化)\s*树", r"系统发育树", r"系统发育信号",
    r"可变区", r"拷贝数", r"物种注释", r"分类学注释",
    r"注释\s*.{0,14}(asv|otu|通路|pathway|功能|kegg|metacyc|humann|profiling)", r"profiling\s*结果",
]
_UPSTREAM = [re.compile(p, re.IGNORECASE) for p in _UPSTREAM_PATTERNS]


def _upstream_processing_request(query: str) -> List[str]:
    """Phrases showing that the request's object is raw data processing,
    tree building, metabolite identification or annotation - work that lies
    before the platform's input contract."""
    hits: List[str] = []
    for pat in _UPSTREAM:
        m = pat.search(query)
        if m and m.group(0).lower() not in [h.lower() for h in hits]:
            hits.append(m.group(0).strip())
    return hits

'''
rep('''def _match_template(query: str) -> Optional[Dict[str, Any]]:''',
    GUARD.lstrip("\n") + '''
def _match_template(query: str) -> Optional[Dict[str, Any]]:''')

# bare "correlation" joins the analysis nouns (it only matters when no module
# was recognised: "run the X correlation analysis" returned the default pipeline)
rep('''    r"hierarchical|permutation|manova|ancova|anova|attribution|capacity|gradient)"''',
    '''    r"hierarchical|permutation|manova|ancova|anova|attribution|capacity|gradient|correlations?)"''')

# ── T3: strong names refuse when only generic modules were recognised ───
rep('''        # Named-analysis guard: nothing was recognised, yet the request names''',
    '''        # Input-contract guard: the request is about raw reads, raw spectra,
        # tree building, metabolite identification or annotation - none of
        # which this platform does, whatever incidental words it contains.
        upstream = _upstream_processing_request(query)
        if upstream:
            return self._out_of_contract_plan(query, upstream)

        # Named-analysis guard: nothing was recognised, yet the request names''')
rep('''        if not detected and not unavailable and not named_unavailable:
            unmatched = _unmatched_named_analyses(query)
            if unmatched:
                return self._unrecognised_analysis_plan(query, unmatched)
''',
    '''        if not detected and not unavailable and not named_unavailable:
            unmatched = _unmatched_named_analyses(query)
            if unmatched:
                return self._unrecognised_analysis_plan(query, unmatched)

        # The same, one level weaker: modules were recognised, but only
        # generic-intent ones ("差异", "通路", "network", scaffolding), while
        # the request names a specific tool it does not know. The generic hit
        # is an incidental word in a longer request, not the analysis asked for.
        if detected and not unavailable and not named_unavailable and not any(
                m not in _GENERIC_INTENT_MODULES for m, _ in detected):
            strong = _unmatched_named_analyses(query, strong_only=True)
            if strong:
                return self._unrecognised_analysis_plan(query, strong)
''')
rep('''    @staticmethod
    def _unrecognised_analysis_plan(query: str, tokens: List[str]) -> ExecutionPlan:''',
    '''    @staticmethod
    def _out_of_contract_plan(query: str, phrases: List[str]) -> ExecutionPlan:
        """Clarification for a request whose object lies before the platform's
        input contract. Final: no LLM plan can make the platform process raw
        data."""
        plan = _clarification_plan(
            query,
            reason=(
                "the request asks for work that lies before this platform's input "
                "(" + ", ".join(phrases[:4]) + "): Meta2bAnalyst starts from "
                "abundance tables (features by samples) and does not process raw "
                "sequencing reads or raw mass spectra, assemble metagenomes, build "
                "phylogenetic trees, identify metabolites or annotate profiling "
                "output, so nothing was planned in its place."
            ),
        )
        plan.unavailable_methods = ["raw-data processing: " + p for p in phrases[:4]]
        return plan

    @staticmethod
    def _unrecognised_analysis_plan(query: str, tokens: List[str]) -> ExecutionPlan:''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-2 patch applied | parse OK")
