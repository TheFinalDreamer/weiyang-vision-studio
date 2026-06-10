#!/usr/bin/env python3
"""
发布日历生成器
功能：根据系列和集数生成发布日历CSV
用法：python generate_publish_calendar.py
"""

import csv
import os
import sys
from datetime import datetime, timedelta

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "outputs")

# 发布配置
PUBLISH_CONFIG = {
    "山海经异兽档案": {
        "schedule": [0, 2, 4],  # 周一三五（0=Mon, 2=Wed, 4=Fri）
        "time": "19:30",
        "tags": "#山海经 #AI视频 #国风 #神话 #未央映像局 #电影感",
        "start_date": "2026-06-12",
    },
}


def generate_calendar(series_name, episodes, start_date_str, weekdays, post_time, tags):
    """生成发布日历"""
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    calendar = []
    ep_index = 0
    current_date = start_date

    while ep_index < episodes:
        if current_date.weekday() in weekdays:
            ep_index += 1
            calendar.append({
                "系列": series_name,
                "集数": ep_index,
                "发布日期": current_date.strftime("%Y-%m-%d"),
                "星期": ["周一","周二","周三","周四","周五","周六","周日"][current_date.weekday()],
                "发布时间": post_time,
                "话题标签": tags,
                "状态": "待发布",
            })
        current_date += timedelta(days=1)

    return calendar


def save_csv(calendar, series_name):
    """保存CSV"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(OUTPUT_DIR, f"publish_calendar_{series_name}_{ts}.csv")

    fields = ["系列", "集数", "发布日期", "星期", "发布时间", "话题标签", "状态"]
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(calendar)

    print(f"✅ 发布日历已生成: {filename}")
    return filename


def main():
    print("📅 未央映像局 — 发布日历生成器")
    print("=" * 50)

    for series_name, config in PUBLISH_CONFIG.items():
        episodes = 10
        calendar = generate_calendar(
            series_name, episodes,
            config["start_date"], config["schedule"],
            config["time"], config["tags"]
        )
        save_csv(calendar, series_name)

        # 打印日历
        print(f"\n📋 {series_name} 发布计划:")
        print(f"{'集数':<6} {'日期':<12} {'星期':<6} {'时间'}")
        print("-" * 34)
        for item in calendar:
            print(f"第{item['集数']:<3}集 {item['发布日期']:<12} {item['星期']:<6} {item['发布时间']}")

        # 预计完成日期
        last = calendar[-1]
        print(f"\n  📅 首播: {calendar[0]['发布日期']}")
        print(f"  📅 完结: {last['发布日期']}")
        print(f"  📊 共 {episodes} 集，跨度 {(datetime.strptime(last['发布日期'], '%Y-%m-%d') - datetime.strptime(calendar[0]['发布日期'], '%Y-%m-%d')).days} 天")


if __name__ == "__main__":
    main()
