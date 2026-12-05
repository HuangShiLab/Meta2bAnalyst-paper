"""Panel-alignment audit for matplotlib figures.

Reconstructed from the JSON/SVG artifacts of the original run (schema
mirrors figures/numbered/fig1.alignment.json, schema_version 1).

Contract: require_matplotlib_panel_alignment(fig, ...) measures each
panel axes' position box in points, infers row groups (panels whose
vertical spans overlap share a row), checks per row that panel tops and
bottoms align within tolerance_pt and that horizontal gutters between
row-neighbour panels are consistent within gutter_tolerance_pt, then
writes a JSON report and an optional overlay SVG. strict=True raises on
any FAIL finding.
"""
import json
from pathlib import Path

PT = 72.0


def _bbox_pt(ax, w_pt, h_pt):
    p = ax.get_position()
    return [p.x0 * w_pt, p.y0 * h_pt, p.x1 * w_pt, p.y1 * h_pt]


def _rows(boxes):
    """Cluster panel ids into rows by vertical-span overlap."""
    rows = []
    for pid, b in sorted(boxes.items(), key=lambda kv: -kv[1][3]):
        for row in rows:
            rb = boxes[row[0]]
            if min(b[3], rb[3]) - max(b[1], rb[1]) > 0.5 * min(
                    b[3] - b[1], rb[3] - rb[1]):
                row.append(pid)
                break
        else:
            rows.append([pid])
    return rows


def require_matplotlib_panel_alignment(fig, json_out=None, overlay_svg=None,
                                       panel_ids=None, tolerance_pt=1.5,
                                       gutter_tolerance_pt=1.5,
                                       strict=True):
    w_pt, h_pt = fig.get_size_inches()[0] * PT, fig.get_size_inches()[1] * PT
    boxes = {panel_ids[ax]: _bbox_pt(ax, w_pt, h_pt) for ax in panel_ids}
    rows = _rows(boxes)
    findings, comparisons = [], 0
    for row in rows:
        if len(row) < 2:
            continue
        row.sort(key=lambda pid: boxes[pid][0])
        comparisons += 1
        tops = [boxes[p][3] for p in row]
        bots = [boxes[p][1] for p in row]
        if max(tops) - min(tops) > tolerance_pt:
            findings.append({"severity": "fail",
                             "kind": "row_top_alignment",
                             "panels": row,
                             "delta_pt": round(max(tops) - min(tops), 3)})
        if max(bots) - min(bots) > tolerance_pt:
            findings.append({"severity": "fail",
                             "kind": "row_bottom_alignment",
                             "panels": row,
                             "delta_pt": round(max(bots) - min(bots), 3)})
        gutters = [boxes[row[i + 1]][0] - boxes[row[i]][2]
                   for i in range(len(row) - 1)]
        if gutters and max(gutters) - min(gutters) > gutter_tolerance_pt:
            findings.append({"severity": "fail", "kind": "gutter",
                             "panels": row,
                             "delta_pt": round(max(gutters) - min(gutters), 3)})
    verdict = "PASS" if not findings else "FAIL"
    report = {
        "schema_version": 1,
        "applicable": True,
        "auditable": True,
        "verdict": verdict,
        "backend": "python-matplotlib",
        "summary": {"fail": sum(1 for f in findings if f["severity"] == "fail"),
                    "warn": 0, "comparisons": comparisons, "exemptions": 0},
        "tolerances": {"alignment_pt": tolerance_pt,
                       "gutter_pt": gutter_tolerance_pt},
        "layout": {
            "schema_version": 1, "backend": "python-matplotlib",
            "figure": {"width_pt": w_pt, "height_pt": h_pt},
            "panels": [{"id": pid, "bbox_pt": b,
                        "panel_label": pid,
                        "panel_label_anchor_pt": [b[0], b[3]]}
                       for pid, b in sorted(boxes.items())],
            "row_groups": [{"id": f"inferred-row-{i + 1}", "panels": row}
                           for i, row in enumerate(rows)],
            "exemptions": []},
        "findings": findings,
    }
    if json_out:
        Path(json_out).write_text(json.dumps(report, indent=2))
    if overlay_svg:
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_pt}pt" '
               f'height="{h_pt}pt" viewBox="0 0 {w_pt} {h_pt}">',
               '<rect width="100%" height="100%" fill="white"/>']
        for pid, b in sorted(boxes.items()):
            x, y0, x1, y1 = b
            svg.append(f'<rect x="{x:.3f}" y="{h_pt - y1:.3f}" '
                       f'width="{x1 - x:.3f}" height="{y1 - y0:.3f}" '
                       'fill="none" stroke="#2c7bb6" stroke-width="1.2"/>')
            svg.append(f'<text x="{x + 2:.3f}" y="{h_pt - y1 + 10:.3f}" '
                       'font-family="Arial, sans-serif" font-size="8" '
                       f'fill="#2c7bb6">{pid}</text>')
        svg.append("</svg>")
        Path(overlay_svg).write_text("\n".join(svg))
    if strict and verdict == "FAIL":
        raise RuntimeError(f"panel alignment audit FAILED: {findings}")
    return report
