#!/usr/bin/env python3
"""
内容日历生成器
用途：生成30天发布日历CSV和Markdown日历表
运行命令：python content_calendar_generator.py
输出：outputs/content_calendar_时间戳.csv + .md
"""

import csv
import os
import sys
from datetime import datetime, timedelta

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


# ============================================================
# 配置区
# ============================================================

CONFIG = {
    "account_name": "墨言视界",
    "start_date": "2026-06-11",  # 起号第一天
    "days": 30,
    # 每周发布计划：星期几 -> (栏目, 最佳发布时间)
    "weekly_schedule": {
        0: ("代码诗词", "19:30"),          # 周一实际是0
        1: ("山海异兽志", "19:30"),        # 周二=1
        2: ("国风冷知识", "12:00"),        # 周三=2
        3: ("历史名场面", "19:30"),        # 周四=3
        4: ("山海异兽志", "19:30"),        # 周五=4
        5: ("AI工具实验室", "12:00"),      # 周六=5
        6: ("历史名场面", "19:30"),        # 周日=6
    },
    # 每期固定话题标签
    "default_tags": {
        "山海异兽志": "#山海经 #AI视频 #国风美学 #中国神话 #墨言视界",
        "历史名场面": "#历史 #AI还原 #中国历史 #名场面 #墨言视界",
        "国风冷知识": "#冷知识 #国风 #传统文化 #涨知识 #墨言视界",
        "AI工具实验室": "#AI工具 #AI视频 #教程 #效率工具 #墨言视界",
        "代码诗词": "#古诗词 #AI还原 #中国文化 #诗意 #墨言视界",
    },
}


def generate_calendar(config):
    """生成30天发布日历"""
    start = datetime.strptime(config["start_date"], "%Y-%m-%d")
    schedule = config["weekly_schedule"]
    calendar = []

    for i in range(config["days"]):
        date = start + timedelta(days=i)
        weekday = date.weekday()  # 0=周一, 6=周日
        column, post_time = schedule.get(weekday, ("内容待定", "19:30"))

        # 计算这是第几天
        day_num = i + 1

        # 判断阶段
        if day_num <= 7:
            phase = "测试期"
        elif day_num <= 14:
            phase = "筛选期"
        elif day_num <= 21:
            phase = "稳定期"
        else:
            phase = "规模化期"

        calendar.append({
            "天数": day_num,
            "日期": date.strftime("%Y-%m-%d"),
            "星期": ["周一", "周二", "周三", "周四", "周五", "周六", "周日"][weekday],
            "栏目": column,
            "发布时间": post_time,
            "阶段": phase,
            "状态": "待发布",
            "话题标签": config["default_tags"].get(column, ""),
        })

    return calendar


def save_csv_calendar(calendar, output_dir="outputs"):
    """保存为CSV格式"""
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/content_calendar_{timestamp}.csv"

    fieldnames = ["天数", "日期", "星期", "栏目", "发布时间", "阶段", "状态", "话题标签"]
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(calendar)

    print(f"✅ CSV日历已生成")
    print(f"📁 保存到: {filename}")
    return filename


def save_markdown_calendar(calendar, output_dir="outputs"):
    """保存为Markdown格式（更直观）"""
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/content_calendar_{timestamp}.md"

    lines = []
    lines.append("# 墨言视界 — 30天发布日历")
    lines.append("")
    lines.append(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    # 按周分组
    current_week = 0
    for i, item in enumerate(calendar):
        week_num = (i // 7) + 1
        if week_num != current_week:
            current_week = week_num
            lines.append(f"## 第{current_week}周")
            lines.append("")
            lines.append("| 日期 | 星期 | 栏目 | 时间 | 阶段 | 状态 |")
            lines.append("|------|------|------|------|------|------|")

        lines.append(
            f"| {item['日期']} | {item['星期']} | {item['栏目']} | "
            f"{item['发布时间']} | {item['阶段']} | {item['状态']} |"
        )

    lines.append("")
    lines.append("## 各栏目发布频次统计")
    lines.append("")

    from collections import Counter
    col_count = Counter(item["栏目"] for item in calendar)
    lines.append("| 栏目 | 发布次数 | 占比 |")
    lines.append("|------|----------|------|")
    for col, count in col_count.most_common():
        pct = count / len(calendar) * 100
        lines.append(f"| {col} | {count} | {pct:.0f}% |")

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✅ Markdown日历已生成")
    print(f"📁 保存到: {filename}")
    return filename


def main():
    print("📅 内容日历生成器")
    print(f"🎬 {CONFIG['account_name']}")
    print("=" * 50)

    calendar = generate_calendar(CONFIG)
    save_csv_calendar(calendar)
    save_markdown_calendar(calendar)

    # 统计
    from collections import Counter
    col_count = Counter(item["栏目"] for item in calendar)
    print("\n📊 30天发布统计：")
    for col, count in col_count.most_common():
        print(f"  {col}: {count} 期")

    print(f"\n  📅 起始日期: {CONFIG['start_date']}")
    print(f"  📅 结束日期: {(datetime.strptime(CONFIG['start_date'], '%Y-%m-%d') + timedelta(days=CONFIG['days']-1)).strftime('%Y-%m-%d')}")

    print("\n💡 提示：")
    print("  - 修改 CONFIG['start_date'] 设置起始日期")
    print("  - 修改 CONFIG['weekly_schedule'] 调整发布计划")
    print("  - 日历生成后可导入手机日历App设置提醒")


if __name__ == "__main__":
    main()
