p = "/tmp/planner_fix4/planner.py"
s = open(p).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)


# ── I4-1  input contract: narrowed where it caught table operations ────────
rep(r'''    r"原始\s*(reads|数据|测序|质谱|下机|fastq)", r"测序\s*(数据|reads|原始)", r"去噪", r"嵌合", r"接头",''',
    r'''    # "原始测序计数" / "测序 reads" are quantities of an abundance table; only
    # the reads themselves are out of contract
    r"原始\s*(reads|数据|质谱|下机|fastq)", r"原始\s*测序\s*数据", r"测序\s*(数据|原始)", r"去噪", r"嵌合", r"接头",''')
rep(r'''    r"操作分类单元", r"(otu|asv)\s*(聚类|簇)", r"聚类\s*(为|成|到)", r"归(为|入)\s*(同一|一个)?\s*(otu|asv)",
]''', r'''    r"操作分类单元", r"(otu|asv)\s*(聚类|簇)", r"聚类\s*(为|成|到)", r"归(为|入)\s*(同一|一个)?\s*(otu|asv)",
    # read-level quality control and pooling, decided before an abundance table
    r"(remove|exclude|discard|filter)\w*\s+(the\s+)?(samples?|subjects?|participants?)\b.{0,60}\b(reads?|sequence output|sequencing depth)",
    r"合并\s*reads?", r"pool\w*\s+(all\s+)?(the\s+)?(merged\s+)?reads",
    r"reads?\s*(的)?\s*(进行)?\s*(预处理|质控|过滤|去噪|拼接|比对|拆分|合并|去除|切除|清洗)", r"引物标签", r"低质量序列",
    r"(样本).{0,16}(reads?|读数|序列数).{0,10}(低|少于|不足|低于)",
    r"(测序)?reads?\s*(数|深度|量).{0,8}(低|少于|不足|低于)",
    r"(剔除|去除|排除|删除)\s*(低|测序)?\s*(reads?|序列数|读数).{0,10}(的)?\s*(样本)",
]''')

# ── I4-2  normalization: the registry's method names and the conversions ────
rep(r'''                      "singleton", "resampl", r"even(ing)?\s+depth", "subsamp"],''',
    r'''                      "singleton", "resampl", r"even(ing)?\s+depth", "subsamp",
                      # the registry's own method names, and the conversions users ask for
                      r"(?<![A-Za-z0-9])clr(?![A-Za-z0-9])", r"(?<![A-Za-z0-9])ilr(?![A-Za-z0-9])",
                      r"(?<![A-Za-z0-9])tss(?![A-Za-z0-9])", r"(?<![A-Za-z0-9])css(?![A-Za-z0-9])",
                      r"(?<![A-Za-z0-9])tmm(?![A-Za-z0-9])", r"(?<![A-Za-z0-9])log1p(?![A-Za-z0-9])",
                      r"(?<![A-Za-z0-9])log10(?![A-Za-z0-9])", "pareto", r"z-?score", "分位数",
                      "中心对数比", "对数比", "摩尔比例", r"molar\s+(proportion|percentage|ratio)",
                      r"pseudo.?count", "伪计数", "平方根转换", r"(?<![A-Za-z0-9])sqrt(?![A-Za-z0-9])",
                      r"log-?transform", "对数转换",
                      # a bare "relative abundance" may just name the table; the
                      # request is a conversion only when it says so
                      r"(计算|转换|换算|comput|convert|calculat)\w*.{0,30}(相对丰度|relative abundance)"],''')

# ── I4-3  an acronym with a digit suffix (ITS1, V3-V4) names data like its stem
rep(r'''        if (tok.upper() in _DATA_ACRONYMS or len(letters) < 3''',
    r'''        if (tok.upper() in _DATA_ACRONYMS or letters in _DATA_ACRONYMS or len(letters) < 3''')

# ── I4-4  DMI (degree of microbial individuality) only in a microbiome context
rep(r'''    "dmi": [r"\bdmi\b", "individuality", "个体.*特异"],''',
    r'''    # "DMI" is also dry-matter intake: the acronym binds only next to a
    # microbiome or individuality word
    "dmi": [r"(?=.*(?:microb|individuality|菌|个体))(?<![A-Za-z0-9])dmi(?![A-Za-z0-9])", "individuality", "个体.*特异"],''')

# ── I4-5  a rank-sum test on taxa IS the marker module's own test ───────────
rep(r'''"clr.*wilcoxon",''', r'''"clr.*wilcoxon",
    # the module's test named for taxa: "Wilcoxon rank sum test ... to identify
    # individual taxa differently represented across groups"
    r"(?=.*\b(taxa|taxon|otus?|asvs?|genus|genera|species|features?)\b)(?=.*\b(wilcoxon|mann-?whitney|rank[- ]sum)\b)",
    r"(?=.*(?:菌|物种|OTU|ASV|特征))(?=.*秩和)",''')
rep(r'''"差异.*代谢物", "differential.{0,30}metabolite"],''',
    r'''"差异.*代谢物", "differential.{0,30}metabolite",
    # the module's test named for metabolites
    r"(?=.*\b(metabolites?|compounds?)\b)(?=.*\b(wilcoxon|mann-?whitney|rank[- ]sum|welch|t-?tests?)\b)"],''')

# ── I4-6  "calculate the power" ─────────────────────────────────────────────
rep(r'''                       "power analysis", "statistical power", "需要多少样本", "sample.?size", "样本含量"],''',
    r'''                       "power analysis", "statistical power", "需要多少样本", "sample.?size", "样本含量",
                       r"(?<![A-Za-z0-9])power(?![A-Za-z0-9])"],''')

# ── I4-7  OTU and ASV are microbiome words ──────────────────────────────────
rep(r'''    r"metagenom|mycobi|virom|菌|微生物|物种|菌株|宏基因组", re.IGNORECASE)''',
    r'''    r"metagenom|mycobi|virom|菌|微生物|物种|菌株|宏基因组|(?<![A-Za-z0-9])otus?(?![A-Za-z0-9])|"
    r"(?<![A-Za-z0-9])asvs?(?![A-Za-z0-9])|amplicon|扩增子", re.IGNORECASE)''')

# ── I4-8 / I4-9  ordinary statistics; operations no module implements ───────
rep(r'''#: an all-caps token directly followed by one of these is a data source''', r'''#: inferential procedures the modules run ON FEATURE TABLES. Asked for variables
#: that are neither omics features nor omics-derived quantities, they are
#: ordinary statistics the platform does not implement.
_INFERENTIAL_PROCEDURE = re.compile(
    r"\bt-?tests?\b|t\s*检验|wilcoxon|mann-?whitney|秩和|anova|manova|ancova|方差分析|"
    r"mixed[- ]effects?|proc mixed|linear (mixed|model|regression)|线性(回归|混合|模型)|"
    r"回归模型|回归分析|regression|回归|spearman|pearson|kruskal|chi-?squared?|卡方|"
    r"correlation analysis|相关分析|logistic regression|生存分析|cox regression|dfbeta|"
    r"sensitivity analysis|敏感性分析|descriptive statistics|描述性统计|group means|均值比较",
    re.IGNORECASE)
_OMICS_QUANTITY = re.compile(
    r"taxa|taxon|genus|genera|species|strain|(?<![A-Za-z0-9])otus?(?![A-Za-z0-9])|(?<![A-Za-z0-9])asvs?(?![A-Za-z0-9])|"
    r"features?|metabolite|compound|microb|bacteri|fung|mycobiom|virom|菌|微生物|物种|菌株|代谢物|真菌|"
    r"分类单元|宏基因组|functional|gene|(?<![A-Za-z0-9])ko(?![A-Za-z0-9])|pathway|通路|功能|"
    r"diversity|多样性|richness|丰富度|abundance|丰度|community|群落|alpha|beta", re.IGNORECASE)


def _ordinary_statistics_request(query: str) -> Optional[str]:
    """The inferential procedure of a request about non-omics variables, if any."""
    m = _INFERENTIAL_PROCEDURE.search(query)
    if not m or _names_a_method(query) or _OMICS_QUANTITY.search(query):
        return None
    return m.group(0)


#: operations on the table itself that no module implements: the platform
#: starts from an abundance table that is already filtered
_UNSUPPORTED_TABLE_OPERATION = re.compile(
    r"(filter|exclude|remove|discard|retain|keep|use only)\w*\s+(the\s+)?(all\s+)?"
    r"(otus?|asvs?|features?|taxa|species|genera)\b.{0,60}"
    r"(fewer than|less than|below|greater than|more than|above|minimum|threshold|prevalence|abundance)|"
    r"(剔除|过滤|去除|排除|保留|仅保留|只保留|只使用)\s*(丰度|计数|序列数|检出率).{0,20}(的)?\s*(otu|asv|特征|物种|分类单元|菌)|"
    r"(otu|asv|特征|物种|分类单元).{0,20}(少于|低于|小于|不足)", re.IGNORECASE)''')
rep(r'''        upstream = _upstream_processing_request(query)
        if upstream:
            return self._out_of_contract_plan(query, upstream)
''', r'''        unsupported = _UNSUPPORTED_TABLE_OPERATION.search(query)
        if unsupported:
            plan = _clarification_plan(
                query, unavailable,
                reason="feature filtering is not an analysis module (Meta2bAnalyst starts from "
                       "an abundance table that is already filtered), so nothing was planned "
                       "in its place",
            )
            plan.unavailable_methods = ["feature filtering"]
            return plan
        ordinary = _ordinary_statistics_request(query)
        if ordinary:
            plan = _clarification_plan(
                query, unavailable,
                reason="ordinary statistics on variables that are not omics features are not "
                       "implemented (the modules analyse feature tables: taxa, metabolites, "
                       "functions and quantities derived from them), so nothing was planned "
                       "in its place",
            )
            plan.unavailable_methods = [ordinary]
            return plan

        upstream = _upstream_processing_request(query)
        if upstream:
            return self._out_of_contract_plan(query, upstream)
''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-4 patch9 applied | parse OK")
