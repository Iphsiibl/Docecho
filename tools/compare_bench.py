#!/usr/bin/env python3
"""对比两次基准测试的结果：哪些指标动了、动了多少、有没有准确度退化。

用法:
    python tools/compare_bench.py baseline tuned
    python tools/compare_bench.py docs/tune/bench-baseline.json docs/tune/bench-tuned.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "tune"

# 允许变慢的幅度（秒）：噪声与机器状态会带来波动，超过这个值才算真的退步
TIME_TOLERANCE_S = 0.15
# 允许下降的幅度（0~1 的比率指标）
ACCURACY_TOLERANCE = 0.002


def load(name: str) -> dict:
    path = Path(name)
    if not path.exists():
        path = DOCS / f"bench-{name}.json"
    if not path.exists():
        raise SystemExit(f"找不到基准文件: {name}")
    return json.loads(path.read_text(encoding="utf-8"))


def key_of(row: dict) -> str:
    for field in ("sample", "variant", "pattern", "dir", "budget"):
        if field in row:
            return f"{row.get(field)}"
    return json.dumps(row, ensure_ascii=False)[:60]


def compare_stage(name: str, before: list[dict], after: list[dict]) -> tuple[list[str], list[str], list[str]]:
    lines: list[str] = []
    b_map = {key_of(r): r for r in before}
    a_map = {key_of(r): r for r in after}
    shared = sorted(set(b_map) & set(a_map))

    time_fields = [k for k in ("median_s", "cli_s", "seconds", "cold_s", "warm2_s",
                               "serial_s", "parallel_s", "md_s", "json_s", "text_s")
                   if any(k in r for r in before + after)]
    acc_fields = [k for k in ("token_recall", "token_precision", "shingle_recall",
                              "char_f1", "char_recall", "char_precision", "cer",
                              "coverage", "occurrence_ratio", "must_contain_ok",
                              "sections_ok", "tables_ok", "same_as_default",
                              "same_text")
                  if any(k in r for r in before + after)]

    header = ["指标"] + [f"{k}" for k in (time_fields + acc_fields)]
    lines.append(f"### {name}（{len(shared)} 项可比）")
    lines.append("| 样本 | " + " | ".join(header[1:]) + " |")
    lines.append("| --- |" + " --- |" * len(header[1:]))

    regressions: list[str] = []
    improvements: list[str] = []

    for key in shared:
        b, a = b_map[key], a_map[key]
        cells: list[str] = []
        changed = False
        for field in time_fields:
            if field not in b and field not in a:
                continue
            bv, av = b.get(field), a.get(field)
            if not isinstance(bv, (int, float)) or not isinstance(av, (int, float)):
                cells.append(str(av))
                continue
            delta = av - bv
            if abs(delta) > TIME_TOLERANCE_S:
                changed = True
                cells.append(f"{bv:.3f}→{av:.3f} ({delta:+.3f}s)")
                if delta > 0:
                    regressions.append(f"{name}/{key}: {field} 慢了 {delta:+.3f}s")
                else:
                    improvements.append(f"{name}/{key}: {field} 快了 {delta:+.3f}s")
            else:
                cells.append(f"{bv:.3f}→{av:.3f}")
        for field in acc_fields:
            if field not in b and field not in a:
                continue
            bv, av = b.get(field), a.get(field)
            if isinstance(bv, bool) or isinstance(av, bool):
                if bv != av:
                    changed = True
                    cells.append(f"{bv}→{av}")
                    if av is False:
                        regressions.append(f"{name}/{key}: {field} 从 {bv} 变成 {av}")
                    else:
                        improvements.append(f"{name}/{key}: {field} 从 {bv} 变成 {av}")
                else:
                    cells.append(str(av))
            elif isinstance(bv, (int, float)) and isinstance(av, (int, float)):
                delta = av - bv
                if abs(delta) > ACCURACY_TOLERANCE:
                    changed = True
                    cells.append(f"{bv:.4f}→{av:.4f} ({delta:+.4f})")
                    if delta < 0:
                        regressions.append(f"{name}/{key}: {field} 下降 {delta:+.4f}")
                    else:
                        improvements.append(f"{name}/{key}: {field} 上升 {delta:+.4f}")
                else:
                    cells.append(f"{bv:.4f}→{av:.4f}")
            else:
                cells.append(str(av))
        if changed:
            lines.append(f"| {key} | " + " | ".join(cells) + " |")
    if len(lines) == 3:
        lines.append("| （无明显变化） |" + " |" * len(header[1:]))
    return lines, regressions, improvements


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("before")
    ap.add_argument("after")
    args = ap.parse_args()

    before = load(args.before)
    after = load(args.after)

    lines = ["# 基准对比", "",
             f"- 基线：`{args.before}`",
             f"- 对比：`{args.after}`", ""]

    all_reg: list[str] = []
    all_imp: list[str] = []
    for stage in ("detect", "parse", "cli", "pdf_options", "render", "budget",
                  "outline", "search", "cache", "collection", "av", "errors", "mcp"):
        b_rows = before.get(stage) or []
        a_rows = after.get(stage) or []
        if not b_rows and not a_rows:
            continue
        stage_lines, reg, imp = compare_stage(stage, b_rows, a_rows)
        lines.extend(stage_lines)
        lines.append("")
        all_reg.extend(reg)
        all_imp.extend(imp)

    lines.append("## 退化清单（必须为空，或逐条说明理由）")
    lines.append("")
    if all_reg:
        for item in all_reg:
            lines.append(f"- ⚠️ {item}")
    else:
        lines.append("- （无）")
    lines.append("")
    lines.append("## 改进清单")
    lines.append("")
    if all_imp:
        for item in all_imp:
            lines.append(f"- ✅ {item}")
    else:
        lines.append("- （无）")
    lines.append("")

    out = DOCS / "bench-diff.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\n写入: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
