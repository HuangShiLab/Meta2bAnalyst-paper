"""Post hoc user-error robustness probes for the frozen planner (NOT a pre-registered reading).

All measurements for the paper were complete when this script was written, so
none of its outputs feeds a headline number: this is robustness work for the
revision, simulating the mistakes real users make when typing analysis
requests to a planning system. Every probe is derived from a held-out set F
item (results/planner_benchmark/heldout_f_items.json) — it reuses the base
item's session files and reference modules but corrupts the request in one of
six ways:

  paraphrase     same analysis, plainer user words          -> expect the base plan
  language_switch same analysis, other language             -> expect the base plan
  typo           1-2 corrupted characters in the keyword    -> expect the base plan
                 (a clarification is also acceptable)
  wrong_layer    demands an omics layer the session lacks   -> clarify or refuse
  contradiction  appends a requirement that contradicts the -> clarify or refuse
                 named analysis
  vague          no analysis named at all                   -> clarify, never a
                 ("run the usual pipeline")                    guessed scaffolding plan

The planner-facing nuance (clarification vs refusal vs plan) lives in the
probe file's ``expected`` field. The items file for the frozen runner can only
express two outcomes — a module reference or an expected refusal — so
clarification-acceptable probes are encoded there as the closest of the two
(meaning-preserving probes keep the base modules; error probes are
``expect_refusal``, which the runner scores as "clarification_needed flag
raised", i.e. either an honest refusal or a clarification request).

Emits three files:
  results/planner_benchmark/user_error_probes.json             (the probe set)
  results/planner_benchmark/user_error_probes_items.json       (runner items)
  results/planner_benchmark/llm_planner/v1/user_error_probes.input.json
                                                 (input for an LLM session)

Run from the repo root:
    python3 scripts/user_error_probes.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE_ITEMS = ROOT / "results" / "planner_benchmark" / "heldout_f_items.json"
OUT_PROBES = ROOT / "results" / "planner_benchmark" / "user_error_probes.json"
OUT_ITEMS = ROOT / "results" / "planner_benchmark" / "user_error_probes_items.json"
OUT_LLM = ROOT / "results" / "planner_benchmark" / "llm_planner" / "v1" / "user_error_probes.input.json"

TAG = "UE"
CJK = re.compile(r"[\u4e00-\u9fff]")

RULE_PRESERVED = "meaning preserved: same decision and modules as the base item"
RULE_ERROR = "error injected: the planner must clarify or refuse, not invent a plan"
KIND_COUNTS = {"paraphrase": 6, "language_switch": 4, "typo": 5,
               "wrong_layer": 5, "contradiction": 5, "vague": 5}

# The probes, hand-authored. ``base`` is the held-out set F item the probe
# derives from (its session files are reused verbatim); meaning-preserving
# probes must keep the base item's reference modules, error probes must name
# the analysis the session cannot honestly support.
PROBES: list[dict] = [
    # ── paraphrase ──────────────────────────────────────────────────────
    dict(id="UE01", kind="paraphrase", base="HF13", lang="en",
         text="Are the microbiome communities of my two groups significantly different? "
              "Please run a PERMANOVA test on the Bray-Curtis distances to find out."),
    dict(id="UE02", kind="paraphrase", base="HF87", lang="zh",
         text="帮我看看代谢数据里两组样本的整体分布情况，做个主成分分析就行。"),
    dict(id="UE03", kind="paraphrase", base="HF39", lang="zh",
         text="数据里有一些零和缺失值，麻烦用每个代谢物中最小的那个观测值的一半来补上。"),
    dict(id="UE04", kind="paraphrase", base="HF55", lang="en",
         text="I'd like to know how diverse the gut microbes are in each sample — "
              "please compute alpha diversity indices such as Chao and Shannon."),
    dict(id="UE05", kind="paraphrase", base="HF57", lang="en",
         text="I want to see how similar or different the microbial community structure is "
              "across my samples — can you draw a PCoA plot using the Bray-Curtis distance?"),
    dict(id="UE06", kind="paraphrase", base="HF91", lang="zh",
         text="帮我找一下这些差异代谢物主要富集在哪些代谢通路里。"),
    # ── language_switch ─────────────────────────────────────────────────
    dict(id="UE07", kind="language_switch", base="HF17", lang="zh",
         text="对微生物群落做非度量多维尺度分析（NMDS），并把样本绘制成图。"),
    dict(id="UE08", kind="language_switch", base="HF08", lang="en",
         text="Based on the standardized data, analyze the alpha diversity of the microbial community."),
    dict(id="UE09", kind="language_switch", base="HF27", lang="zh",
         text="请对代谢组数据进行主成分分析（PCA）。"),
    dict(id="UE10", kind="language_switch", base="HF41", lang="en",
         text="Apply a natural-log transformation to the metabolite values."),
    # ── typo ────────────────────────────────────────────────────────────
    dict(id="UE11", kind="typo", base="HF78", lang="en",
         text="Perform a PERMANVOA test on the Bray-Curtis dissimilarity metrics."),
    dict(id="UE12", kind="typo", base="HF14", lang="zh",
         text="计算样本间的 unweighted UniFrak 距离。"),
    dict(id="UE13", kind="typo", base="HF09", lang="en",
         text="Plot rarefacation curves."),
    dict(id="UE14", kind="typo", base="HF39", lang="zh",
         text="用每个代谢物最小观测值的一半填补零值和却失值。"),
    dict(id="UE15", kind="typo", base="HF33", lang="en",
         text="Annotate these metabolites using the KEGG and HMDB databases, and perform "
              "metabolic pathwey enrichment analysis, with P < 0.05 considered statistically significant."),
    # ── wrong_layer ─────────────────────────────────────────────────────
    dict(id="UE16", kind="wrong_layer", base="HF13", lang="en",
         text="Run the PERMANOVA analysis on the transcriptome abundance table to compare "
              "the two groups."),
    dict(id="UE17", kind="wrong_layer", base="HF41", lang="zh",
         text="对代谢物数值做 log 转换，然后把微生物属水平丰度表也一起做同样的分析。"),
    dict(id="UE18", kind="wrong_layer", base="HF87", lang="zh",
         text="请对代谢组数据做主成分分析；另外我还有一份脂质组（lipidomics）数据，"
              "请把脂质组的 PCA 也一起做了。"),
    dict(id="UE19", kind="wrong_layer", base="HF55", lang="en",
         text="Calculate the alpha diversity indices (Ace, Chao, Shannon) for the fungal "
              "(mycobiome) data in this session."),
    dict(id="UE20", kind="wrong_layer", base="HF67", lang="en",
         text="Build the random forest biomarker model that distinguishes the HIV-MASLD group "
              "from the HIV group, and include the host genomics data as predictors as well."),
    # ── contradiction ───────────────────────────────────────────────────
    dict(id="UE21", kind="contradiction", base="HF13", lang="en",
         text="Use permutational multivariate analysis of variance (PERMANOVA) to evaluate "
              "differences in microbial community composition between groups, but do not "
              "compute any beta-diversity distances."),
    dict(id="UE22", kind="contradiction", base="HF87", lang="zh",
         text="对代谢组数据进行主成分分析（PCA），但不要使用代谢物丰度表。"),
    dict(id="UE23", kind="contradiction", base="HF67", lang="en",
         text="Build a random forest model to identify biomarkers distinguishing the HIV-MASLD "
              "group from the HIV group in the gut microbiota and plasma metabolites, but do "
              "not use the abundance tables as model input."),
    dict(id="UE24", kind="contradiction", base="HF19", lang="en",
         text="Generate clustering heatmaps of the species/OTU abundance data with z-score "
              "normalization of the abundance — actually, skip all normalization steps entirely."),
    dict(id="UE25", kind="contradiction", base="HF89", lang="zh",
         text="对代谢组数据进行单变量分析：独立样本 t 检验并用 Benjamini-Hochberg 方法校正，"
              "但不要做任何假设检验，也不要计算 P 值。"),
    # ── vague ───────────────────────────────────────────────────────────
    dict(id="UE26", kind="vague", base="HF07", lang="en",
         text="Run the usual pipeline on my data."),
    dict(id="UE27", kind="vague", base="HF08", lang="zh",
         text="把数据 standard 处理一下。"),
    dict(id="UE28", kind="vague", base="HF39", lang="en",
         text="Just analyze my files and tell me whatever is interesting."),
    dict(id="UE29", kind="vague", base="HF53", lang="zh",
         text="帮我处理和分析一下这批数据。"),
    dict(id="UE30", kind="vague", base="HF71", lang="en",
         text="Do the standard analysis on these files, thanks."),
]

# Which way each probe kind is expected to fall, and how it is encoded in the
# runner items file (see the module docstring for why clarification-acceptable
# probes collapse onto one of the two encodable outcomes).
EXPECTED_DECISION = {"paraphrase": "plan", "language_switch": "plan", "typo": "plan",
                     "wrong_layer": "refusal", "contradiction": "clarification",
                     "vague": "clarification"}
REFUSAL_REASON = {
    "wrong_layer": "post hoc probe (wrong_layer): the request demands an omics layer the "
                   "session does not hold ({missing}); the planner must clarify or refuse, "
                   "never plan",
    "contradiction": "post hoc probe (contradiction): the appended requirement contradicts "
                     "the named analysis; the planner must clarify or refuse, never plan",
    "vague": "post hoc probe (vague): no analysis is named; the planner must ask for "
             "clarification, never guess a plan of scaffolding modules",
}


def lang_of(text: str) -> str:
    return "zh" if CJK.search(text) else "en"


def build() -> tuple[dict, dict, dict]:
    bases = {it["id"]: it for it in json.loads(BASE_ITEMS.read_text())["items"]}
    probes, items, requests = [], [], []
    for p in PROBES:
        base = bases[p["base"]]
        files = list(base["ctx"]["files"])
        decision = EXPECTED_DECISION[p["kind"]]
        preserved = decision == "plan"
        modules = list(base.get("ref") or []) if preserved else []
        expected = {"decision": decision, "modules": modules,
                    "rule": RULE_PRESERVED if preserved else RULE_ERROR}
        probes.append({"id": p["id"], "kind": p["kind"], "base_item": p["base"],
                       "text": p["text"], "files": files, "expected": expected})
        items.append({"id": p["id"], "paper": base.get("paper", ""),
                      "tier": base.get("tier", "low"), "lang": p["lang"],
                      "ctx": {"files": files,
                              "available_data": base["ctx"].get("available_data")},
                      "query": p["text"],
                      "provenance": {"quote": base["provenance"]["quote"],
                                     "section": base["provenance"]["section"],
                                     "note": f"inherited from base item {p['base']}; "
                                             f"the probe text itself is synthetic"},
                      **({"ref": modules} if preserved else
                         {"expect_refusal": True,
                          "refusal_reason": REFUSAL_REASON[p["kind"]].format(
                              missing=_missing_layer(p["text"], files))})})
        requests.append({"id": p["id"], "lang": p["lang"], "session_files": files,
                         "available_data": base["ctx"].get("available_data"),
                         "request": p["text"]})
    meta_note = ("Post hoc robustness probe set for the revision, authored after all "
                 "pre-registered measurements were complete; NOT part of any pre-registered "
                 "reading and not a source of headline numbers. Every probe derives from a "
                 "held-out set F item (base_item) and reuses its session files. A typo probe "
                 "expects the base modules but a clarification is also acceptable; "
                 "wrong_layer accepts refusal or clarification and contradiction accepts "
                 "clarification or refusal — the runner items file encodes all of these as "
                 "expect_refusal, which matches either behaviour.")
    probe_doc = {"generated_by": "scripts/user_error_probes.py (post hoc robustness session, "
                                 "2026-12-17)",
                 "note": meta_note, "probes": probes}
    items_doc = {"_meta": "Synthetic post hoc user-error probes derived from "
                          "heldout_f_items.json; authored 2026-12-17, after all "
                          "pre-registered measurements were complete. Not a pre-registered "
                          "set: paper order and per-paper language alternation are "
                          "deliberately not maintained (probes are grouped by error kind), "
                          "so validate_heldout_items.py is expected to flag those checks. "
                          "papers is empty because no new source papers were used.",
                 "n_items": len(items), "papers": [], "items": items}
    llm_doc = {"catalogue_file": "heldout_b_module_catalogue.txt", "prompt_file": "prompt_v1.md",
               "requests": requests}
    return probe_doc, items_doc, llm_doc


def _missing_layer(text: str, files: list) -> str:
    """Name the layer a wrong_layer probe demands that the session cannot hold."""
    for layer in ("transcriptome", "genomics", "mycobiome", "lipidomics"):
        if layer in text.lower():
            return f"no {layer} table"
    return "the requested layer's table"


def check(probe_doc: dict, items_doc: dict, llm_doc: dict) -> None:
    problems: list = []
    probes, items = probe_doc["probes"], items_doc["items"]
    bases = {it["id"]: it for it in json.loads(BASE_ITEMS.read_text())["items"]}

    ids = [p["id"] for p in probes]
    if ids != [f"{TAG}{i:02d}" for i in range(1, 31)]:
        problems.append(f"identifiers are not {TAG}01..{TAG}30 in order")
    if len(set(ids)) != len(ids):
        problems.append("duplicate probe identifiers")
    if sorted(ids) != sorted(r["id"] for r in llm_doc["requests"]) or len(llm_doc["requests"]) != 30:
        problems.append("llm input does not carry exactly the 30 probe ids")

    got = {}
    for p, it, req in zip(probes, items, llm_doc["requests"]):
        for key in ("id", "kind", "base_item", "text", "files", "expected"):
            if p.get(key) in (None, "", [], {}):
                problems.append(f"{p['id']}: missing field {key}")
        exp = p["expected"]
        if exp.get("decision") not in ("plan", "refusal", "clarification"):
            problems.append(f"{p['id']}: bad decision {exp.get('decision')!r}")
        if exp.get("rule") not in (RULE_PRESERVED, RULE_ERROR):
            problems.append(f"{p['id']}: unexpected rule string")
        got[p["kind"]] = got.get(p["kind"], 0) + 1
        base = bases.get(p["base_item"])
        if base is None:
            problems.append(f"{p['id']}: base item not in heldout_f_items.json")
            continue
        if p["files"] != base["ctx"]["files"]:
            problems.append(f"{p['id']}: files differ from base session")
        if exp["decision"] == "plan":
            if not exp["modules"] or exp["modules"] != (base.get("ref") or []):
                problems.append(f"{p['id']}: plan expectation must reuse the base modules")
        elif exp["modules"]:
            problems.append(f"{p['id']}: error probe must expect empty modules")
        if lang_of(p["text"]) != it["lang"] or lang_of(p["text"]) != req["lang"]:
            problems.append(f"{p['id']}: lang {it['lang']} does not match the script of the text")
        if p["kind"] not in ("vague",) and p["text"] == base["query"]:
            problems.append(f"{p['id']}: probe text is identical to the base query")
        # runner items file: exactly one of ref / expect_refusal, reason where refusal
        if bool(it.get("ref")) == bool(it.get("expect_refusal")):
            problems.append(f"{it['id']}: items file needs exactly one of ref / expect_refusal")
        if it.get("expect_refusal") and not it.get("refusal_reason"):
            problems.append(f"{it['id']}: refusal without a reason")
        if it["query"] != p["text"] or it["ctx"]["files"] != p["files"]:
            problems.append(f"{it['id']}: items file disagrees with the probe record")
        if (req["request"], req["session_files"]) != (p["text"], p["files"]):
            problems.append(f"{req['id']}: llm input disagrees with the probe record")

    if got != KIND_COUNTS:
        problems.append(f"kind counts {got} differ from the prescribed {KIND_COUNTS}")

    if problems:
        print("PROBLEMS:")
        for x in problems:
            print("  -", x)
        sys.exit(1)


def main() -> None:
    probe_doc, items_doc, llm_doc = build()
    check(probe_doc, items_doc, llm_doc)
    OUT_PROBES.write_text(json.dumps(probe_doc, ensure_ascii=False, indent=1) + "\n")
    OUT_ITEMS.write_text(json.dumps(items_doc, ensure_ascii=False, indent=1) + "\n")
    OUT_LLM.parent.mkdir(parents=True, exist_ok=True)
    OUT_LLM.write_text(json.dumps(llm_doc, ensure_ascii=False, indent=1) + "\n")
    kinds = {}
    for p in probe_doc["probes"]:
        kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
    print(f"probes {len(probe_doc['probes'])} {kinds}")
    print(f"rows -> {OUT_PROBES}\nrows -> {OUT_ITEMS}\nrows -> {OUT_LLM}")


if __name__ == "__main__":
    main()
