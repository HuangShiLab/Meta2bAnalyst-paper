p = "/tmp/planner_fix2/planner.py"
s = open(p).read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor count {s.count(old)} != {n}: {old[:90]!r}"
    s = s.replace(old, new)

# (1) the registry files pathway enrichment under the microbiome layer, but the
#     module enriches any list of differential features (hypergeometric test on
#     the feature index); "KEGG enrichment of these metabolites" is therefore
#     not scoped away by the word "metabolites"
rep(r'''    reqs = spec.input_requirements
    needs_mb = reqs.get("microbiome") == "required"
    needs_met = reqs.get("metabolome") == "required"
    # an integration module needs both layers: naming one does not rule the other out
    if needs_mb and needs_met:
        return False
    return (needs_mb and not data_types["microbiome"]) or (needs_met and not data_types["metabolome"])''',
    r'''    if module in _NOT_LAYER_SCOPED:
        return False
    reqs = spec.input_requirements
    needs_mb = reqs.get("microbiome") == "required"
    needs_met = reqs.get("metabolome") == "required"
    # an integration module needs both layers: naming one does not rule the other out
    if needs_mb and needs_met:
        return False
    return (needs_mb and not data_types["microbiome"]) or (needs_met and not data_types["metabolome"])''')
rep(r'''def _layer_ruled_out(module: str, data_types: Dict[str, bool]) -> bool:''',
    r'''#: modules the registry files under one layer although they take the features
#: of either (pathway enrichment tests a list of differential features)
_NOT_LAYER_SCOPED = frozenset({"pathway_kegg"})


def _layer_ruled_out(module: str, data_types: Dict[str, bool]) -> bool:''')
# (2) withdrawn: "regression model controlling for covariates" is a MaAsLin-type
#     request only when the response is taxon abundance; as a bare phrase it also
#     fires on "alpha diversity ... adjusting for" and "regress coordinates on"
rep(r'''r"混杂.{0,6}(因素|变量).{0,16}(调整|校正|控制|纳入)",
                 r"(回归|regression)\w*\s*(模型|models?)?.{0,24}(控制|校正|纳入|controlling|adjusting|accounting)",''',
    r'''r"混杂.{0,6}(因素|变量).{0,16}(调整|校正|控制|纳入)",''')
# (3) "taxa and metabolites" alone is not a correlation request; the template
#     alternative needs an association word
rep(r'''            r"(genera|genus|taxa|microbe\w*|bacteri\w*)\b.*\b(with|and|against|vs\.?|versus)\b.*metabolit",''',
    r'''            r"(?=.*\b(correlat\w*|associat\w*|co-?occurr\w*|relationship|related)\b)"
            r"(genera|genus|taxa|microbe\w*|bacteri\w*)\b.*\b(with|and|against|vs\.?|versus)\b.*metabolit",''')
open(p, "w").write(s)
import ast; ast.parse(s); print("iteration-2 patch6 applied | parse OK")
