#!/usr/bin/env python3
"""生成小红书接广选题的月度运营看板（dashboard.html）。

读取广告主信号记录表（CSV）、月度选题计划（Markdown）与行业事件日历（JSON），
合并成一个 data JSON 并注入看板模板，输出自包含 HTML。

用法示例：
  python3 scripts/generate_dashboard.py
  python3 scripts/generate_dashboard.py --month 2026-09
  python3 scripts/generate_dashboard.py --tracker work/tracker.csv --topics work/plan.md \
      --events work/events.json --stats "inquiries=3,contacts=2,deals=1,cpe=3.8" \
      --output outputs/dashboard.html
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path


def parse_tracker(path: Path) -> list[dict]:
    """解析广告主信号记录表 CSV → signals 列表。"""
    signals = []
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not any((row.get(k) or "").strip() for k in row):
                continue
            topics = []
            for i in (1, 2, 3):
                v = (row.get(f"选题{i}") or "").strip()
                if v and "待补" not in v:
                    topics.append(v)
            signals.append(
                {
                    "company": (row.get("公司名") or "").strip(),
                    "product": (row.get("产品") or "").strip(),
                    "source": (row.get("信号来源") or "").strip() or "其他",
                    "priority": (row.get("优先级") or "").strip() or "灰色",
                    "hitCount": (row.get("命中标准数") or "").strip() or "—",
                    "expectedDate": (row.get("预计投放时间") or "").strip() or "—",
                    "contact": (row.get("联系人备注") or "").strip() or "—",
                    "topics": topics,
                }
            )
    return signals


def parse_topics(path: Path) -> list[dict]:
    """解析月度选题计划 Markdown 表格 → topics 列表。"""
    lines = path.read_text(encoding="utf-8").splitlines()
    topics = []
    header_idx = None
    for i, line in enumerate(lines):
        if line.strip().startswith("|") and "选题标题" in line:
            header_idx = i
            break
    if header_idx is None:
        return topics

    header = [c.strip() for c in lines[header_idx].strip().strip("|").split("|")]

    def col(name):
        return header.index(name) if name in header else None

    idx = {k: col(v) for k, v in {
        "date": "发布日期", "title": "选题标题", "approach": "思路",
        "signal": "对应信号", "status": "状态",
    }.items()}
    if idx["date"] is None or idx["title"] is None:
        return topics

    for line in lines[header_idx + 1:]:
        s = line.strip()
        if not s.startswith("|"):
            break
        cells = [c.strip() for c in s.strip().strip("|").split("|")]
        date = cells[idx["date"]] if idx["date"] < len(cells) else ""
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            continue
        def cell(key):
            i = idx[key]
            return cells[i] if i is not None and i < len(cells) else ""
        topics.append(
            {
                "date": date,
                "title": cell("title"),
                "approach": cell("approach") or "其他",
                "signal": cell("signal") or "—",
                "status": cell("status") or "待发布",
            }
        )
    return topics


def parse_stats(path: Path) -> dict:
    """从选题计划 Markdown 的月末复盘段提取合作漏斗统计。"""
    text = path.read_text(encoding="utf-8")
    stats = {}
    m = re.search(r"广告咨询数[:：]\s*(\d+)", text)
    if m:
        stats["adInquiries"] = int(m.group(1))
    m = re.search(r"建联数[:：]\s*(\d+)", text)
    if m:
        stats["contacts"] = int(m.group(1))
    m = re.search(r"实际合作数[:：]\s*(\d+)", text)
    if m:
        stats["deals"] = int(m.group(1))
    return stats


def parse_stats_arg(raw: str) -> dict:
    """解析 --stats 'inquiries=2,contacts=1,deals=0,cpe=4.2'。"""
    keys = {
        "inquiries": "adInquiries",
        "contacts": "contacts",
        "deals": "deals",
        "cpe": "avgCpe",
    }
    out = {}
    for item in raw.split(","):
        if "=" not in item:
            continue
        k, v = item.split("=", 1)
        k = k.strip().lower()
        if k in keys:
            out[keys[k]] = int(v) if k != "cpe" else v.strip()
    return out


def load_events(path: Path) -> list[dict]:
    """读取行业事件日历 JSON（支持顶层数组或 {"events": [...]}）。"""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    return data.get("events", [])


def main() -> int:
    here = Path(__file__).resolve().parent
    skill_dir = here.parent
    parser = argparse.ArgumentParser(description="生成小红书接广选题月度运营看板")
    parser.add_argument("--tracker", type=Path, default=skill_dir / "assets/advertiser-signal-tracker.csv")
    parser.add_argument("--topics", type=Path, default=skill_dir / "assets/monthly-topic-plan.md")
    parser.add_argument("--events", type=Path, default=skill_dir / "assets/calendar-events.json")
    parser.add_argument("--template", type=Path, default=skill_dir / "assets/dashboard-template.html")
    parser.add_argument("--month", default=None, help="看板基准月份，格式 YYYY-MM，默认当月")
    parser.add_argument("--stats", default=None, help='合作统计覆盖，如 "inquiries=2,contacts=1,deals=0,cpe=4.2"')
    parser.add_argument("--output", type=Path, default=Path("dashboard.html"))
    parser.add_argument("--account", default=None, help="账号定位文案，默认：接广专用 / 科技-AI")
    args = parser.parse_args()

    for p, label in ((args.tracker, "信号记录表"), (args.topics, "选题计划"), (args.events, "事件日历"), (args.template, "看板模板")):
        if not p.exists():
            print(f"[错误] 找不到{label}：{p}", file=sys.stderr)
            return 1

    signals = parse_tracker(args.tracker)
    topics = parse_topics(args.topics)
    events = load_events(args.events)
    stats = parse_stats(args.topics)
    if args.stats:
        stats.update(parse_stats_arg(args.stats))
    month = args.month or ""
    if not month and topics:
        month = topics[0]["date"][:7]

    data = {
        "title": "小红书接广选题 · 月度运营看板",
        "account": args.account or "接广专用 / 科技-AI",
        "month": month,
        "stats": stats,
        "signals": signals,
        "topics": topics,
        "events": events,
    }

    template = args.template.read_text(encoding="utf-8")
    placeholder = "__DASHBOARD_DATA__"
    if placeholder not in template:
        print("[错误] 看板模板中找不到数据占位符 __DASHBOARD_DATA__", file=sys.stderr)
        return 1
    html = template.replace(placeholder, json.dumps(data, ensure_ascii=False, indent=2))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html, encoding="utf-8")

    print(f"[OK] 看板已生成：{args.output.resolve()}")
    print(f"     信号 {len(signals)} 条 · 选题 {len(topics)} 条 · 事件 {len(events)} 条 · 基准月 {month or '（未指定）'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
