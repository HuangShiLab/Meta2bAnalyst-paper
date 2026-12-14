"""Validate a held-out item file independently of the session that authored it.

Written for held-out set E and applied retroactively to sets A-D, so that the
same checks are on record for every set. The checks are the ones the
pre-registrations claim:

  1  identifiers unique and consecutive, items in paper order
  2  exactly one of `ref` / `expect_refusal` per item; a reference naming more
     than one module is tier high
  3  every referenced module exists in the module registry; no module that needs
     two omics layers is referenced in a one-layer session
  4  every provenance quote occurs verbatim in the saved source text
     (whitespace-insensitive; nothing else is removed)
  5  request language alternates by step order within each paper
  6  no source paper shared with an earlier set; no request a near-duplicate of
     an earlier request (similarity ratio > 0.8)
  7  context has the shape the benchmark runner reads (`files`, optional
     `available_data`) and is constant within a paper

Usage:
  python3 scripts/validate_heldout_items.py --items results/planner_benchmark/heldout_e_items.json \
      --sources /tmp/heldout_e_src \
      --earlier results/planner_benchmark/heldout_a_items.json ...
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from difflib import SequenceMatcher
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PMC = re.compile(r"PMC\d+")


def squash(s: str) -> str:
    """Whitespace-insensitive form. Nothing else is removed: comparison signs
    and angle brackets stay, because Methods sentences contain them."""
    return re.sub(r"\s+", "", s)


def source_text(path: Path) -> str:
    """Whitespace-insensitive text of a saved source. JATS XML (set B) is
    unescaped and loses its element tags; only tags are removed, and a "<" that
    is a comparison sign (followed by a space or a digit) is not a tag."""
    t = path.read_text(errors="replace")
    if path.suffix == ".xml":
        t = re.sub(r"</?[A-Za-z][^<>]*>", " ", unescape(t))
    return squash(t)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", required=True)
    ap.add_argument("--sources", help="directory holding <paper>/methods.txt")
    ap.add_argument("--registry", default=str(ROOT / "results" / "module_registry_dump.json"))
    ap.add_argument("--earlier", nargs="*", default=[])
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    raw = Path(a.items).read_bytes()
    d = json.loads(raw)
    items = d["items"]
    problems: list = []
    say = (lambda *x: None) if a.quiet else print
    say(f"file {a.items}\nsha256 {hashlib.sha256(raw).hexdigest()}")
    say(f"items {len(items)} (n_items field: {d.get('n_items')})")
    if d.get("n_items") != len(items):
        problems.append("n_items differs from the number of items")

    # 1 ── identifiers ────────────────────────────────────────────────────
    ids = [it["id"] for it in items]
    prefix = re.match(r"[A-Z]+", ids[0]).group(0)
    want = [f"{prefix}{i:02d}" for i in range(1, len(items) + 1)]
    if ids != want:
        problems.append(f"identifiers are not consecutive {want[0]}..{want[-1]}")
    if len(set(ids)) != len(ids):
        problems.append("duplicate identifiers")
    order = [it.get("paper", "") for it in items]
    if order != sorted(order):
        problems.append("items are not in paper order")

    # 2 ── reference shape ────────────────────────────────────────────────
    n_mod = n_ref = 0
    for it in items:
        if bool(it.get("ref")) == bool(it.get("expect_refusal")):
            problems.append(f"{it['id']}: must carry exactly one of ref / expect_refusal")
        if it.get("ref"):
            n_mod += 1
            if len(it["ref"]) > 1 and it.get("tier") != "high":
                problems.append(f"{it['id']}: several reference modules but tier {it.get('tier')}")
        else:
            n_ref += 1
            if not it.get("refusal_reason"):
                problems.append(f"{it['id']}: refusal without a reason")
    say(f"routed {n_mod}, refusal {n_ref}")

    # 3 ── registry ───────────────────────────────────────────────────────
    reg = json.loads(Path(a.registry).read_text())["modules"]
    referenced = sorted({m for it in items for m in (it.get("ref") or [])})
    for m in referenced:
        if m not in reg:
            problems.append(f"module {m} is not in the registry")
    for it in items:
        for m in it.get("ref") or []:
            req = reg.get(m, {}).get("input_requirements", {})
            two_layers = req.get("microbiome") == "required" and req.get("metabolome") == "required"
            files = it["ctx"]["files"]
            has = {"microbiome": any("microbiome" in f for f in files),
                   "metabolome": any("metabol" in f for f in files)}
            if two_layers and not (has["microbiome"] and has["metabolome"]):
                problems.append(f"{it['id']}: {m} needs two layers, session holds {files}")
            for layer in ("microbiome", "metabolome"):
                if req.get(layer) == "required" and not has[layer]:
                    problems.append(f"{it['id']}: {m} needs {layer}, session holds {files}")
    say(f"modules referenced ({len(referenced)}): {', '.join(referenced)}")

    # 4 ── quotes ─────────────────────────────────────────────────────────
    src_hash = {}
    if a.sources:
        ok = 0
        # a set's source folders need not be named after its papers (set B keeps
        # candidate papers too): a quote is looked for in every saved Methods text
        saved = sorted(Path(a.sources).rglob("methods*.txt")) + sorted(Path(a.sources).rglob("*.xml"))
        texts = [(mp, source_text(mp)) for mp in saved]
        for it in items:
            direct = Path(a.sources) / it.get("paper", "") / "methods.txt"
            pool = [(direct, source_text(direct))] if direct.exists() else texts
            q = squash(it["provenance"]["quote"])
            hit = next((mp for mp, text in pool if q and q in text), None)
            if hit is None:
                problems.append(f"{it['id']}: quote not found verbatim in any saved source")
                continue
            ok += 1
            src_hash.setdefault(it.get("paper", ""), (hit.parent.name, hashlib.sha256(hit.read_bytes()).hexdigest()))
        say("source folder / sha256: " + ", ".join(f"{p} {h[0]} {h[1][:16]}" for p, h in sorted(src_hash.items())))
        signs = sum(1 for it in items if re.search(r"[<>]", it["provenance"]["quote"]))
        say(f"quotes found verbatim: {ok} of {len(items)}; with comparison signs: {signs}")

    # 5 ── language alternation ───────────────────────────────────────────
    cjk = re.compile(r"[\u4e00-\u9fff]")
    for p in sorted(set(order)):
        seq = [it["lang"] for it in items if it.get("paper") == p]
        if any(seq[i] == seq[i + 1] for i in range(len(seq) - 1)):
            problems.append(f"{p}: language does not alternate by step order")
    for it in items:
        has_cjk = bool(cjk.search(it["query"]))
        if (it["lang"] == "zh") != has_cjk:
            problems.append(f"{it['id']}: language {it['lang']} does not match the script of the request")
    langs = {}
    for it in items:
        langs[it["lang"]] = langs.get(it["lang"], 0) + 1
    say(f"languages {langs}")

    # 6 ── overlap with earlier sets ──────────────────────────────────────
    earlier_pmc = set()
    earlier_queries = []
    for f in a.earlier:
        x = json.loads(Path(f).read_text())
        for p in x.get("papers") or []:
            earlier_pmc |= set(PMC.findall(p.get("url", "")))
        earlier_queries += [(it["id"], it["query"]) for it in x["items"]]
    mine_pmc = set()
    for p in d.get("papers") or []:
        mine_pmc |= set(PMC.findall(p.get("url", "")))
    shared = mine_pmc & earlier_pmc
    if shared:
        problems.append(f"source papers shared with earlier sets: {sorted(shared)}")
    if len(mine_pmc) != len(d.get("papers") or []):
        problems.append("a paper record has no PMC identifier")
    near = []
    for it in items:
        q = norm(it["query"])
        for eid, eq in earlier_queries:
            if SequenceMatcher(None, q, norm(eq)).ratio() > 0.8:
                near.append((it["id"], eid))
    if near:
        problems.append(f"near-duplicates of earlier requests: {near}")
    say(f"sources {len(mine_pmc)}; earlier sets {len(a.earlier)} ({len(earlier_pmc)} papers, "
        f"{len(earlier_queries)} requests); shared sources {len(shared)}; near-duplicates {len(near)}")

    # 7 ── context shape ──────────────────────────────────────────────────
    for it in items:
        if set(it["ctx"]) - {"files", "available_data"} or "files" not in it["ctx"]:
            problems.append(f"{it['id']}: unexpected context keys {sorted(it['ctx'])}")
    for p in sorted(set(order)):
        ctxs = {json.dumps(it["ctx"], sort_keys=True) for it in items if it.get("paper") == p}
        if len(ctxs) != 1:
            problems.append(f"{p}: context changes within the paper")
    contexts = {}
    for it in items:
        contexts[it["ctx"].get("available_data", "?")] = contexts.get(it["ctx"].get("available_data", "?"), 0) + 1
    tiers = {}
    for it in items:
        tiers[it.get("tier")] = tiers.get(it.get("tier"), 0) + 1
    say(f"contexts {contexts}; tiers {tiers}")

    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  -", p)
        return 1
    say("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
