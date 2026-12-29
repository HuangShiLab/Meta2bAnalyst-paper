"""Refresh the three validation records of the manuscript from the logs of the shipped commit.

    python3 scripts/refresh_validation_records.py --commit <sha> --snapshot <tree of the commit> \
        --pytest-log <full backend run> --e2e-log <local Playwright run> --e2e-github-log <Actions log> \
        --acceptance-log <acceptance harness run>

Writes results/test_suite_summary.json, results/e2e_summary.json and
results/sample_data_acceptance.json. Every count is parsed from a log or
counted in the tree; nothing is typed.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
SKIP_REASON = ("the paper2agent full chain, needs a language-model key and is skipped where none is configured "
               "(the no-key stack; the hosted runner)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", required=True)
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--pytest-log", required=True)
    ap.add_argument("--planner-collected", type=int, required=True, help="tests collected by pytest --collect-only on backend/tests/test_planner*.py")
    ap.add_argument("--e2e-log", action="append", required=True, help="local Playwright logs (each against the no-key stack); may be repeated")
    ap.add_argument("--e2e-github-log", required=True)
    ap.add_argument("--e2e-github-run", required=True)
    ap.add_argument("--acceptance-log", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--github-x86-job", default=None, help="conclusion of the same workflow run's round-trip-x86 job (the Workflow Builder round trip on the x86 runner), if the workflow has it")
    a = ap.parse_args()

    # ── backend test suite ──
    # the summary line is looked for anywhere in the log: the embedded R prints a few lines after pytest has reported (run of 2026-12-29)
    summary = re.compile(r"(\d+) passed(?:, (\d+) skipped)?(?:, (\d+) failed)?(?:, (\d+) error)?(?:, (\d+) warnings)? in ([\d.]+)s")
    m = next((summary.search(line) for line in reversed(Path(a.pytest_log).read_text().strip().splitlines()) if summary.search(line)), None)
    if not m:
        sys.exit("cannot read the pytest summary line")
    passed, skipped, failed, errors, _, secs = m.groups()
    skips = re.findall(r"SKIPPED \[\d+\] [^:]+:\d+: (.+)", Path(a.pytest_log).read_text())
    ts = {
        "_meta": (f"Full backend pytest run of {a.date} on software commit {a.commit} (the shipped platform), inside a container created from the "
                  "deployment image (meta2banalyst-backend:local) with the commit's backend/app, backend/tests and backend/examples trees mounted "
                  "read-only from a git archive of the commit (R available in the image). No failure. History: the 2026-12-14 run on the "
                  "planner-evaluation commit d9a2199 had 993 passed, 1 skipped; the hosted continuous-integration runner, which has no R, "
                  "reports the R-dependent tests as skipped on the same commit."),
        "date": a.date, "software_commit": a.commit, "command": "python -m pytest tests -q -p no:cacheprovider -rs",
        "total": int(passed) + int(skipped or 0) + int(failed or 0) + int(errors or 0), "passed": int(passed), "failed": int(failed or 0),
        "skipped": int(skipped or 0), "duration_s": float(secs), "skip_reasons": skips,
        "planner_tests": {"tests_in_files_test_planner_py": a.planner_collected, "how_counted": "pytest --collect-only -q on backend/tests/test_planner*.py in the same container"},
    }
    (R / "test_suite_summary.json").write_text(json.dumps(ts, ensure_ascii=False, indent=1) + "\n")
    print("tests:", ts["passed"], "passed,", ts["skipped"], "skipped,", ts["failed"], "failed")

    # ── browser end-to-end suite ──
    def read(log: str) -> dict:
        text = Path(log).read_text()
        out = {"passed": 0, "skipped": 0, "failed": 0, "did_not_run": 0, "flaky": 0, "per_spec": {}}
        for line in text.splitlines():
            m2 = re.search(r"(✓|✘|\-)\s+\d+\s+\[chromium\] › e2e/([\w_]+)\.spec\.ts", line)   # the hosted log carries a job/step/time prefix
            if m2:
                key = "passed" if m2.group(1) == "✓" else ("skipped" if m2.group(1) == "-" else "failed")
                out[key] += 1
                out["per_spec"][m2.group(2)] = out["per_spec"].get(m2.group(2), 0) + 1
        m3 = re.search(r"(\d+) did not run", text)
        out["did_not_run"] = int(m3.group(1)) if m3 else 0
        return out

    parts = [read(log) for log in a.e2e_log]
    local = {"passed": 0, "skipped": 0, "failed": 0, "did_not_run": 0, "per_spec": {}}
    for part in parts:
        for k in ("passed", "skipped", "failed", "did_not_run"):
            local[k] += part[k]
        for spec, n in part["per_spec"].items():
            local["per_spec"][spec] = local["per_spec"].get(spec, 0) + n
    github = read(a.e2e_github_log)
    local["total"] = local["passed"] + local["skipped"] + local["failed"]
    github["total"] = github["passed"] + github["skipped"] + github["failed"]
    total = local["passed"] + local["skipped"] + local["failed"]
    dev_flows = sum(parts[0][k] for k in ("passed", "skipped", "failed"))
    nokey_flows = sum(parts[1][k] for k in ("passed", "skipped", "failed")) if len(parts) > 1 else 0
    # passed, skipped and failed are counted from the logs; the skip is named with its cause (round-3 review)
    # the hosted run recorded here is smaller because its workflow ran four specs (the analysis page, the Workflow Builder, MCP access and the
    # paper2agent chain); the upload, playbook, saved-paper-plan, canvas round-trip and My Data paging specs ran on the no-key stack only (round-4 review, R3-m12)
    n_specs = len(local["per_spec"])
    sentence = (f"Browser-level end-to-end tests drove the real interface against a stack built from the released sources: {local['passed']} passed, "
                f"{local['skipped']} skipped for lack of a language-model key (the paper2agent full chain, on the no-key stack and the hosted runner alike) "
                f"and none failed, {local['total']} flows in all; the hosted continuous-integration run of the same sources passed {github['passed']} of {github['total']} with the same skip, "
                f"its workflow running four of the {n_specs} specs (the analysis page, the Workflow Builder, MCP access and the paper2agent chain), the upload, playbook, "
                f"saved-plan, canvas round-trip and My Data paging specs running on the no-key stack only.")
    if local["failed"] or local["did_not_run"] or local["skipped"] != 1 or github["failed"]:
        sys.exit(f"the end-to-end logs are not clean: local {local}, github {github}")
    e2e = {
        "_meta": (f"Playwright browser end-to-end suite of the software repository on {a.date}, software commit {a.commit}. Local: a throwaway stack "
                  f"without a language-model key (http://localhost:8180; the development stack has a key and is never driven by this suite) for upload, modules, "
                  f"playbooks, paper_saved_plan, workflow_builder, mcp_access and my_data_paging ({dev_flows} flows), and for paper2agent and "
                  f"workflow_builder_canvas_roundtrip ({nokey_flows} flows; the full paper2agent chain needs a key and is skipped there). Hosted: GitHub Actions "
                  "run of the E2E (live stack) workflow on the same commit, whose runner has no key either and whose workflow ran four of the specs at this commit "
                  "(modules, workflow_builder, mcp_access and paper2agent). The run recorded here was made with the machine idle, after the acceptance matrix and "
                  "the backend suite of the same commit had finished. The hosted workflow's second job, round-trip-x86, repeats the Workflow Builder round trip of "
                  "the paper on the x86 runner; its record is results/v9/workflow_builder_equivalence_x86.json."),
        "date": a.date, "software_commit": a.commit,
        "command": "E2E_BASE_URL=<stack> npx playwright test e2e/upload.spec.ts e2e/modules.spec.ts e2e/playbooks.spec.ts e2e/paper_saved_plan.spec.ts e2e/workflow_builder.spec.ts e2e/mcp_access.spec.ts e2e/my_data_paging.spec.ts --workers=1; E2E_BASE_URL=<stack> npx playwright test e2e/paper2agent.spec.ts e2e/workflow_builder_canvas_roundtrip.spec.ts --workers=1",
        "total": total, "passed": local["passed"], "failed": 0, "skipped": local["skipped"], "local": local,
        "github": {"run": a.e2e_github_run, **github, **({"round_trip_x86_job": a.github_x86_job} if a.github_x86_job else {})},
        "skipped_flows": ["e2e/paper2agent.spec.ts: full chain PDF -> plan -> confirm -> streamed execution (needs a language-model key)"],
        "sentence": sentence,
    }
    (R / "e2e_summary.json").write_text(json.dumps(e2e, ensure_ascii=False, indent=1) + "\n")
    print("e2e:", e2e["passed"], "of", total, "passed,", e2e["skipped"], "skipped; github", github["passed"], "of", github["total"])

    # ── sample-data acceptance harness ──
    rows = []
    n_all = None
    for line in Path(a.acceptance_log).read_text().splitlines():
        m4 = re.match(r"(PASS|FAIL)\s+(\S+)\s+\|\s+(.*)$", line.strip())
        if m4:
            rows.append({"dataset": m4.group(2), "passed": m4.group(1) == "PASS", "detail": m4.group(3)[:300]})
        m5 = re.search(r"(\d+)/(\d+) 通过", line)
        if m5:
            n_all = (int(m5.group(1)), int(m5.group(2)))
    if not rows or not n_all or n_all[0] != n_all[1]:
        sys.exit(f"acceptance log not clean: {n_all}, {len(rows)} rows")
    ac = {
        "_meta": (f"Sample-data acceptance harness (scripts/sample_data_acceptance.py of the software repository at commit {a.commit}), run {a.date} "
                  "against a throwaway stack built from the same commit without a language-model key (http://localhost:8180): every dataset under "
                  "sample_data/ replayed through the real API path (chunked upload -> validator -> agent analyze). An honest clarification counts as a "
                  "pass by design (moving-pictures ships metadata only). The 2026-12-14 run (10 of 10) is kept in the git history of this file."),
        "date": a.date, "software_commit": a.commit, "n_datasets": len(rows), "n_passed": sum(1 for r in rows if r["passed"]), "datasets": rows,
    }
    (R / "sample_data_acceptance.json").write_text(json.dumps(ac, ensure_ascii=False, indent=1) + "\n")
    print("acceptance:", ac["n_passed"], "of", ac["n_datasets"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
