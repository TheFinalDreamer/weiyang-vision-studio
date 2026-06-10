#!/usr/bin/env python3
"""
抖音数据追踪器
用途：手动录入视频数据，自动计算表现评分，生成数据趋势报告
运行命令：python douyin_data_tracker.py
功能：
  - add: 添加新视频数据
  - list: 查看所有记录
  - report: 生成数据报告
  - score: 计算单条视频综合评分
交互式使用，也支持命令行参数
"""

import csv
import os
import sys
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


# ============================================================
# 配置
# ============================================================

DATA_FILE = "outputs/video_data_records.csv"
FIELD_NAMES = [
    "发布日期", "发布时间", "视频标题", "栏目", "时长(秒)",
    "播放量", "完播率(%)", "2秒跳出率(%)", "5秒留存率(%)", "平均观看时长(秒)",
    "点赞", "评论", "收藏", "转发", "涨粉", "主页访问", "封面点击率(%)",
    "标题类型", "钩子类型", "画风", "BGM",
    "是否投流", "投流金额(元)", "备注", "复盘结论", "下次优化方向",
    # 自动计算字段
    "点赞率(%)", "评论率(%)", "收藏率(%)", "转发率(%)", "涨粉率(%)",
    "综合评分", "评级", "录入时间",
]


def calculate_rates(record):
    """根据播放量自动计算各项比率"""
    try:
        plays = int(record.get("播放量", 0))
        if plays == 0:
            return record

        likes = int(record.get("点赞", 0))
        comments = int(record.get("评论", 0))
        saves = int(record.get("收藏", 0))
        shares = int(record.get("转发", 0))
        new_fans = int(record.get("涨粉", 0))

        record["点赞率(%)"] = f"{likes / plays * 100:.2f}"
        record["评论率(%)"] = f"{comments / plays * 100:.2f}"
        record["收藏率(%)"] = f"{saves / plays * 100:.2f}"
        record["转发率(%)"] = f"{shares / plays * 100:.2f}"
        record["涨粉率(%)"] = f"{new_fans / plays * 100:.2f}"
    except (ValueError, ZeroDivisionError):
        pass

    return record


def calculate_score(record):
    """计算综合评分（满分100）"""
    try:
        plays = int(record.get("播放量", 0))
        if plays == 0:
            return 0, "N/A"

        likes = int(record.get("点赞", 0))
        comments = int(record.get("评论", 0))
        saves = int(record.get("收藏", 0))
        shares = int(record.get("转发", 0))
        new_fans = int(record.get("涨粉", 0))
        completion = float(record.get("完播率(%)", 0))
        retention_5s = float(record.get("5秒留存率(%)", 0))
        duration = int(record.get("时长(秒)", 30))
        avg_watch = float(record.get("平均观看时长(秒)", 0))

        like_rate = likes / plays
        comment_rate = comments / plays
        save_rate = saves / plays
        share_rate = shares / plays
        fan_rate = new_fans / plays

        # 传播力（35分）
        play_score = min(plays / 100000, 1) * 15
        like_score = min(like_rate / 0.05, 1) * 10
        share_score = min(share_rate / 0.02, 1) * 10

        # 吸引力（25分）
        completion_score = min(completion / 40, 1) * 10
        retention_score = min(retention_5s / 70, 1) * 10
        avg_watch_score = min(avg_watch / duration / 0.8, 1) * 5

        # 转化力（20分）
        comment_score = min(comment_rate / 0.01, 1) * 8
        save_score = min(save_rate / 0.03, 1) * 7
        fan_score = min(fan_rate / 0.005, 1) * 5

        total = (play_score + like_score + share_score +
                 completion_score + retention_score + avg_watch_score +
                 comment_score + save_score + fan_score)

        # 内容力（20分）需要手动输入，默认给10分基础分
        # 在record中可以通过备注或手动修改评分来调整
        total += 10

        # 评级
        if total >= 85:
            grade = "S级·爆款"
        elif total >= 70:
            grade = "A级·优质"
        elif total >= 55:
            grade = "B级·合格"
        elif total >= 40:
            grade = "C级·偏差"
        else:
            grade = "D级·失败"

        return round(total, 1), grade

    except (ValueError, ZeroDivisionError, TypeError) as e:
        return 0, f"计算错误: {e}"


def init_data_file():
    """初始化数据文件（如果不存在）"""
    os.makedirs("outputs", exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=FIELD_NAMES)
            writer.writeheader()
        print(f"✅ 数据文件已创建: {DATA_FILE}")


def add_record():
    """交互式添加新视频数据"""
    print("\n📝 添加新视频数据")
    print("=" * 50)

    record = {}
    for field in FIELD_NAMES[:28]:  # 前28个是手动输入字段
        value = input(f"  {field} (回车跳过): ").strip()
        record[field] = value

    # 自动计算
    record = calculate_rates(record)
    score, grade = calculate_score(record)
    record["综合评分"] = score
    record["评级"] = grade
    record["录入时间"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 追加到CSV
    with open(DATA_FILE, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELD_NAMES)
        writer.writerow(record)

    print(f"\n✅ 数据已保存")
    print(f"📊 综合评分: {score}分 | 评级: {grade}")
    print(f"📈 点赞率: {record.get('点赞率(%)', 'N/A')}%")
    print(f"💬 评论率: {record.get('评论率(%)', 'N/A')}%")


def list_records():
    """列出所有记录摘要"""
    if not os.path.exists(DATA_FILE):
        print("❌ 暂无数据记录")
        return

    with open(DATA_FILE, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        records = list(reader)

    if not records:
        print("❌ 暂无数据记录")
        return

    print(f"\n📋 共 {len(records)} 条记录")
    print("=" * 80)
    print(f"{'日期':<12} {'标题':<30} {'播放':>8} {'点赞率':>8} {'评分':>6} {'评级'}")
    print("-" * 80)

    for r in records:
        title = r.get("视频标题", "")[:28]
        date = r.get("发布日期", "")[:10]
        plays = r.get("播放量", "0")
        like_rate = r.get("点赞率(%)", "0")
        score = r.get("综合评分", "0")
        grade = r.get("评级", "N/A")
        print(f"{date:<12} {title:<30} {plays:>8} {like_rate:>8}% {score:>6} {grade}")


def generate_report():
    """生成数据分析报告"""
    if not os.path.exists(DATA_FILE):
        print("❌ 暂无数据记录")
        return

    with open(DATA_FILE, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        records = list(reader)

    if not records:
        print("❌ 暂无数据记录")
        return

    print(f"\n📊 数据报告 (共 {len(records)} 条)")
    print("=" * 60)

    # 基础统计
    plays_list = [int(r.get("播放量", 0)) for r in records]
    scores = []
    for r in records:
        s = r.get("综合评分", "0")
        try:
            scores.append(float(s))
        except ValueError:
            scores.append(0)

    print(f"\n📈 播放量统计：")
    print(f"  总计: {sum(plays_list):,}")
    print(f"  平均: {sum(plays_list)//len(plays_list):,}")
    print(f"  最高: {max(plays_list):,}")
    print(f"  最低: {min(plays_list):,}")

    if scores:
        print(f"\n⭐ 评分统计：")
        print(f"  平均分: {sum(scores)/len(scores):.1f}")
        print(f"  最高分: {max(scores):.1f}")
        print(f"  最低分: {min(scores):.1f}")

    # 按栏目统计
    from collections import defaultdict
    col_stats = defaultdict(lambda: {"count": 0, "plays": 0, "scores": []})
    for r in records:
        col = r.get("栏目", "未知")
        col_stats[col]["count"] += 1
        col_stats[col]["plays"] += int(r.get("播放量", 0))
        try:
            col_stats[col]["scores"].append(float(r.get("综合评分", 0)))
        except ValueError:
            pass

    print(f"\n📂 栏目表现：")
    print(f"{'栏目':<16} {'数量':>4} {'总播放':>10} {'平均播放':>10} {'平均分':>6}")
    print("-" * 52)
    for col, stats in col_stats.items():
        avg_plays = stats["plays"] // stats["count"]
        avg_score = sum(stats["scores"]) / len(stats["scores"]) if stats["scores"] else 0
        print(f"{col:<16} {stats['count']:>4} {stats['plays']:>10,} {avg_plays:>10,} {avg_score:>6.1f}")

    # 导出报告
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"outputs/data_report_{timestamp}.txt"
    with open(report_file, "w", encoding="utf-8") as f:
        f.write(f"数据报告 - {datetime.now().strftime('%Y-%m-%d')}\n")
        f.write(f"总记录数: {len(records)}\n")
        f.write(f"总播放量: {sum(plays_list):,}\n")
        f.write(f"平均播放: {sum(plays_list)//len(plays_list):,}\n")
    print(f"\n📁 报告已导出: {report_file}")


def print_help():
    """打印帮助信息"""
    print("""
🎬 抖音数据追踪器

用法: python douyin_data_tracker.py [命令]

命令:
  add      - 添加新视频数据（交互式录入）
  list     - 查看所有记录摘要
  report   - 生成数据分析报告
  score    - 计算单条视频评分（手动输入关键指标）
  help     - 显示此帮助

示例:
  python douyin_data_tracker.py add
  python douyin_data_tracker.py report
""")


def quick_score():
    """快速计算评分（不保存）"""
    print("\n🧮 快速评分计算器")
    print("=" * 50)
    try:
        plays = int(input("  播放量: "))
        likes = int(input("  点赞数: "))
        comments = int(input("  评论数: "))
        saves = int(input("  收藏数: "))
        shares = int(input("  转发数: "))
        new_fans = int(input("  涨粉数: "))
        completion = float(input("  完播率(%): "))
        retention_5s = float(input("  5秒留存率(%): "))
        duration = int(input("  视频时长(秒): "))
        avg_watch = float(input("  平均观看时长(秒): "))

        record = {
            "播放量": plays, "点赞": likes, "评论": comments,
            "收藏": saves, "转发": shares, "涨粉": new_fans,
            "完播率(%)": completion, "5秒留存率(%)": retention_5s,
            "时长(秒)": duration, "平均观看时长(秒)": avg_watch,
        }
        score, grade = calculate_score(record)
        print(f"\n📊 综合评分: {score}分 | 评级: {grade}")
    except ValueError:
        print("❌ 输入格式错误，请输入数字")


def main():
    init_data_file()

    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
    else:
        cmd = "help"

    if cmd == "add":
        add_record()
    elif cmd == "list":
        list_records()
    elif cmd == "report":
        generate_report()
    elif cmd == "score":
        quick_score()
    else:
        print_help()


if __name__ == "__main__":
    main()
