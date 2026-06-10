#!/usr/bin/env python3
"""
项目完整性检查器
功能：检查每个episode是否缺少10个标准文件，输出缺失清单
用法：python check_project_integrity.py
      python check_project_integrity.py --series 001_山海经
"""

import os
import sys
import argparse
from collections import defaultdict

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO_PROJECTS_DIR = os.path.join(PROJECT_ROOT, "07_视频项目")

REQUIRED_EPISODE_FILES = [
    "01_正式剧本.md",
    "02_分镜脚本.md",
    "03_AI绘图提示词.md",
    "04_AI视频提示词.md",
    "05_配音台词.md",
    "06_字幕文案.srt",
    "07_封面标题.md",
    "08_发布文案.md",
    "09_剪辑说明.md",
    "10_验收清单.md",
]

REQUIRED_SERIES_FILES = [
    "00_系列设定.md",
    "01_总剧本.md",
    "02_分集规划.md",
    "03_角色设定.md",
    "04_视觉风格.md",
    "05_统一提示词.md",
    "06_发布计划.md",
    "07_数据复盘.md",
]


def check_episode(ep_dir):
    """检查单个episode的完整性"""
    missing = []
    empty = []
    for req_file in REQUIRED_EPISODE_FILES:
        filepath = os.path.join(ep_dir, req_file)
        if not os.path.exists(filepath):
            missing.append(req_file)
        elif os.path.getsize(filepath) < 100:  # 小于100字节视为空模板
            empty.append(req_file)
    return missing, empty


def check_series(series_dir):
    """检查整个系列的完整性"""
    results = {}

    # 检查系列级文件
    series_missing = []
    for req_file in REQUIRED_SERIES_FILES:
        filepath = os.path.join(series_dir, req_file)
        if not os.path.exists(filepath):
            series_missing.append(req_file)

    results["_series_"] = {"missing": series_missing, "empty": [], "is_series": True}

    # 检查每个episode
    for item in sorted(os.listdir(series_dir)):
        item_path = os.path.join(series_dir, item)
        if os.path.isdir(item_path) and item.startswith("episode_"):
            missing, empty = check_episode(item_path)
            results[item] = {"missing": missing, "empty": empty, "is_series": False}

    return results


def print_results(series_name, results):
    """打印检查结果"""
    total_missing = 0
    total_empty = 0

    # 系列级
    series_result = results.get("_series_", {})
    if series_result:
        sm = series_result["missing"]
        total_missing += len(sm)
        print(f"\n📂 系列级文件:")
        if sm:
            for f in sm:
                print(f"  ❌ 缺失: {f}")
        else:
            print(f"  ✅ 全部完整 ({len(REQUIRED_SERIES_FILES)}个文件)")

    # 分集
    ep_results = {k: v for k, v in results.items() if not v["is_series"]}
    print(f"\n📹 分集检查 ({len(ep_results)}个):")

    all_ok = True
    for ep_name in sorted(ep_results.keys()):
        r = ep_results[ep_name]
        missing = r["missing"]
        empty = r["empty"]
        total_missing += len(missing)
        total_empty += len(empty)

        if missing or empty:
            all_ok = False
            status = []
            if missing:
                status.append(f"缺{len(missing)}个")
            if empty:
                status.append(f"{len(empty)}个待填充")
            print(f"  ⚠️ {ep_name}: {', '.join(status)}")
            for f in missing:
                print(f"      ❌ 缺失: {f}")
            for f in empty:
                print(f"      📝 待填充: {f}")
        else:
            print(f"  ✅ {ep_name}: 完整")

    print(f"\n{'='*50}")
    if all_ok and total_missing == 0 and total_empty == 0:
        print(f"✅ 项目完整！所有文件就绪。")
    else:
        print(f"📊 总计: {total_missing}个缺失, {total_empty}个待填充")


def main():
    parser = argparse.ArgumentParser(description='项目完整性检查器 - 未央映像局')
    parser.add_argument('--series', '-s', help='指定系列（如001_山海经），不指定则检查所有')
    args = parser.parse_args()

    print("🔍 未央映像局 — 项目完整性检查")
    print("=" * 50)

    if not os.path.exists(VIDEO_PROJECTS_DIR):
        print("❌ 07_视频项目/ 目录不存在")
        return

    if args.series:
        # 查找指定系列
        series_dir = os.path.join(VIDEO_PROJECTS_DIR, args.series)
        if not os.path.isdir(series_dir):
            for d in os.listdir(VIDEO_PROJECTS_DIR):
                if args.series in d:
                    series_dir = os.path.join(VIDEO_PROJECTS_DIR, d)
                    break
            else:
                print(f"❌ 未找到系列: {args.series}")
                return

        results = check_series(series_dir)
        print_results(args.series, results)
    else:
        # 检查所有系列
        for item in sorted(os.listdir(VIDEO_PROJECTS_DIR)):
            item_path = os.path.join(VIDEO_PROJECTS_DIR, item)
            if os.path.isdir(item_path) and item[0].isdigit() and item != "000_项目模板":
                print(f"\n{'='*50}")
                print(f"📁 {item}")
                print(f"{'='*50}")
                results = check_series(item_path)
                print_results(item, results)


if __name__ == "__main__":
    main()
