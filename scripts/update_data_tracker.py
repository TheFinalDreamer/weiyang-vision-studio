#!/usr/bin/env python3
"""
数据追踪更新器
功能：手动录入视频数据到CSV，自动计算表现评分
用法：python update_data_tracker.py add    # 交互式添加
      python update_data_tracker.py list   # 查看记录
      python update_data_tracker.py report # 生成报告
"""

import csv
import os
import sys
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, "09_数据复盘")
DATA_FILE = os.path.join(DATA_DIR, "视频数据记录表.csv")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "outputs")

FIELD_NAMES = [
    "系列", "集数", "视频标题", "发布日期", "发布时间", "视频时长(秒)",
    "播放量", "完播率(%)", "2秒跳出率(%)", "5秒留存率(%)", "平均观看时长(秒)",
    "点赞", "评论", "收藏", "转发", "涨粉", "主页访问", "封面点击率(%)",
    "标题类型", "钩子类型", "画风", "BGM",
    "是否投流", "投流金额(元)", "备注", "复盘结论", "下次优化方向",
    "点赞率(%)", "评论率(%)", "收藏率(%)", "转发率(%)", "涨粉率(%)",
    "表现分", "评级", "录入时间",
]


def init_data_file():
    """初始化数据文件"""
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=FIELD_NAMES)
            writer.writeheader()
        print(f"✅ 数据文件已创建: {DATA_FILE}")
    return DATA_FILE


def calculate_rates(record):
    """自动计算各项比率"""
    try:
        plays = int(record.get("播放量", 0))
        if plays == 0:
            return record
        for key, field in [("点赞率(%)", "点赞"), ("评论率(%)", "评论"),
                           ("收藏率(%)", "收藏"), ("转发率(%)", "转发"),
                           ("涨粉率(%)", "涨粉")]:
            val = int(record.get(field, 0))
            record[key] = f"{val / plays * 100:.2f}"
    except (ValueError, ZeroDivisionError):
        pass
    return record


def calculate_score(record):
    """计算表现分（满分100）"""
    try:
        plays = int(record.get("播放量", 0))
        if plays == 0:
            return 0, "无数据"

        likes = int(record.get("点赞", 0))
        comments = int(record.get("评论", 0))
        saves = int(record.get("收藏", 0))
        shares = int(record.get("转发", 0))
        new_fans = int(record.get("涨粉", 0))
        completion = float(record.get("完播率(%)", 0))
        retention_5s = float(record.get("5秒留存率(%)", 0))
        duration = int(record.get("视频时长(秒)", 30))
        avg_watch = float(record.get("平均观看时长(秒)", 0))

        # 传���力 (35分)
        play_score = min(plays / 50000, 1) * 15
        like_rate = likes / plays
        share_rate = shares / plays
        like_score = min(like_rate / 0.05, 1) * 10
        share_score = min(share_rate / 0.02, 1) * 10

        # 吸引力 (25分)
        comp_score = min(completion / 40, 1) * 10
        ret_score = min(retention_5s / 70, 1) * 10
        avg_score = min(avg_watch / duration / 0.8, 1) * 5 if duration > 0 else 0

        # 转化力 (20分)
        comment_rate = comments / plays
        save_rate = saves / plays
        fan_rate = new_fans / plays
        comment_score = min(comment_rate / 0.01, 1) * 8
        save_score = min(save_rate / 0.03, 1) * 7
        fan_score = min(fan_rate / 0.005, 1) * 5

        # 内容力 (20分) — 基础分
        content_base = 10

        total = (play_score + like_score + share_score + comp_score +
                 ret_score + avg_score + comment_score + save_score +
                 fan_score + content_base)

        if total >= 85: grade = "S·爆款"
        elif total >= 70: grade = "A·优质"
        elif total >= 55: grade = "B·合格"
        elif total >= 40: grade = "C·偏差"
        else: grade = "D·失败"

        return round(total, 1), grade
    except (ValueError, ZeroDivisionError, TypeError):
        return 0, "计算异常"


def add_record():
    """交互式添加数据"""
    print("\n📝 添加视频数据")
    print("=" * 50)

    record = {}
    manual_fields = FIELD_NAMES[:26]  # 前26个手动输入
    for field in manual_fields:
        val = input(f"  {field} (回车跳过): ").strip()
        record[field] = val

    record = calculate_rates(record)
    score, grade = calculate_score(record)
    record["表现分"] = score
    record["评级"] = grade
    record["录入时间"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    init_data_file()
    with open(DATA_FILE, 'a', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=FIELD_NAMES)
        writer.writerow(record)

    print(f"\n✅ 已保存 | 表现分: {score} | 评级: {grade}")
    if plays := int(record.get("播放量", 0)):
        print(f"   播放: {plays} | 点赞率: {record.get('点赞率(%)', 'N/A')}% | 完播率: {record.get('完播率(%)', 'N/A')}%")


def list_records():
    """列出记录"""
    if not os.path.exists(DATA_FILE):
        print("❌ 暂无数据")
        return

    with open(DATA_FILE, 'r', encoding='utf-8-sig') as f:
        records = list(csv.DictReader(f))

    if not records:
        print("❌ 暂无数据")
        return

    print(f"\n📋 共 {len(records)} 条")
    print(f"{'日期':<12} {'系列':<10} {'标题':<24} {'播放':>8} {'评分':>6} {'评级'}")
    print("-" * 72)
    for r in records[-20:]:  # 最近20条
        date = r.get("发布日期", "")[:10]
        series = r.get("系列", "")[:8]
        title = r.get("视频标题", "")[:22]
        plays = r.get("播放量", "0")
        score = r.get("表现分", "0")
        grade = r.get("评级", "N/A")
        print(f"{date:<12} {series:<10} {title:<24} {plays:>8} {score:>6} {grade}")


def generate_report():
    """生成报告"""
    if not os.path.exists(DATA_FILE):
        print("❌ 暂无数据")
        return

    with open(DATA_FILE, 'r', encoding='utf-8-sig') as f:
        records = list(csv.DictReader(f))
    if not records:
        print("❌ 暂无数据")
        return

    plays_list = [int(r.get("播放量", 0)) for r in records]
    scores = [float(r.get("表现分", 0)) for r in records if r.get("表现分")]

    print(f"\n📊 数据报告 ({len(records)}条)")
    print("=" * 50)
    print(f"总播放: {sum(plays_list):,}")
    print(f"均播放: {sum(plays_list)//len(plays_list):,}")
    print(f"最高播放: {max(plays_list):,}")
    if scores:
        print(f"均评分: {sum(scores)/len(scores):.1f}")
        print(f"最高评分: {max(scores):.1f}")

    # 按系列统计
    from collections import defaultdict
    series_stats = defaultdict(lambda: {"count": 0, "plays": 0})
    for r in records:
        s = r.get("系列", "未知")
        series_stats[s]["count"] += 1
        series_stats[s]["plays"] += int(r.get("播放量", 0))

    print(f"\n📂 系列表现:")
    for s, st in series_stats.items():
        avg = st["plays"] // st["count"]
        print(f"  {s}: {st['count']}条 | 均播放 {avg:,}")

    # 导出
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = os.path.join(OUTPUT_DIR, f"data_report_{ts}.txt")
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(f"未央映像局 数据报告 {datetime.now().strftime('%Y-%m-%d')}\n")
        f.write(f"总记录: {len(records)} | 总播放: {sum(plays_list):,}\n")
    print(f"\n📁 报告: {report_file}")


def main():
    init_data_file()

    if len(sys.argv) > 1:
        cmd = sys.argv[1]
    else:
        cmd = "help"

    if cmd == "add":
        add_record()
    elif cmd == "list":
        list_records()
    elif cmd == "report":
        generate_report()
    else:
        print("用法: python update_data_tracker.py [add|list|report]")


if __name__ == "__main__":
    main()
