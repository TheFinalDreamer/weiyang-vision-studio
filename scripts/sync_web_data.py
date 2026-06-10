#!/usr/bin/env python3
"""sync_web_data.py — 从视频项目目录同步数据到 web/src/data/

从 07_视频项目/ 中提取系列、分集、标题、描述等信息，
生成可直接用于 web 前端的 JSON 数据文件。

用法:
    python scripts/sync_web_data.py                    # 同步所有数据
    python scripts/sync_web_data.py --series 001_山海经  # 仅同步指定系列
    python scripts/sync_web_data.py --output json       # 输出 JSON 格式
    python scripts/sync_web_data.py --output ts         # 输出 TypeScript 格式 (默认)
"""

import argparse
import csv
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
VIDEO_PROJECT_DIR = PROJECT_ROOT / "07_视频项目"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
WEB_DATA_DIR = PROJECT_ROOT / "web" / "src" / "data"

SERIES_ORDER = [
    "001_山海经", "002_西游异闻录", "003_西方神话重构",
    "004_日本规则怪谈", "005_中式规则怪谈", "006_未来废土档案",
    "007_原创异常档案", "008_原创暗黑科幻战争宇宙",
    "009_东方志怪夜谈", "010_不存在的电影预告片",
]

SERIES_META = {
    "001_山海经": {
        "id": "shanhaijing",
        "title": "山海经异兽档案",
        "subtitle": "如果山海经是真的",
        "category": "东方神话 / 国风志怪",
        "universe": "东方神话宇宙",
        "status": "active",
    },
    "002_西游异闻录": {
        "id": "xiyou",
        "title": "西游异闻录",
        "subtitle": "西行路上，不止取经人",
        "category": "东方神魔 / 古典重构",
        "universe": "东方神话宇宙",
        "status": "planned",
    },
    "003_西方神话重构": {
        "id": "western-myth",
        "title": "西方神话重构",
        "subtitle": "诸神的另一种可能",
        "category": "世界神话 / 暗黑史诗",
        "universe": "世界神话宇宙",
        "status": "planned",
    },
    "004_日本规则怪谈": {
        "id": "japanese-kaidan",
        "title": "日本规则怪谈",
        "subtitle": "有些规则，不能违反",
        "category": "怪谈 / 规则恐怖",
        "universe": "怪谈宇宙",
        "status": "planned",
    },
    "005_中式规则怪谈": {
        "id": "chinese-kaidan",
        "title": "中式规则怪谈",
        "subtitle": "老规矩里，藏着不该被打开的门",
        "category": "怪谈 / 中式恐怖",
        "universe": "怪谈宇宙",
        "status": "planned",
    },
    "006_未来废土档案": {
        "id": "wasteland",
        "title": "未来废土档案",
        "subtitle": "文明崩塌之后",
        "category": "科幻 / 末日文明",
        "universe": "科幻宇宙",
        "status": "planned",
    },
    "007_原创异常档案": {
        "id": "anomaly",
        "title": "原创异常档案",
        "subtitle": "已被归档的异常记录",
        "category": "规则怪谈 / 异常档案",
        "universe": "原创宇宙",
        "status": "planned",
    },
    "008_原创暗黑科幻战争宇宙": {
        "id": "dark-scifi",
        "title": "原创暗黑科幻战争宇宙",
        "subtitle": "黑暗纪元，银河燃烧",
        "category": "科幻战争 / 黑暗史诗",
        "universe": "原创宇宙",
        "status": "planned",
    },
    "009_东方志怪夜谈": {
        "id": "oriental-weird",
        "title": "东方志怪夜谈",
        "subtitle": "搜神、聊斋、民间异闻",
        "category": "东方志怪 / 民间传说",
        "universe": "东方神话宇宙",
        "status": "planned",
    },
    "010_不存在的电影预告片": {
        "id": "fake-trailers",
        "title": "不存在的电影预告片",
        "subtitle": "这些电影从未上映",
        "category": "AI原创短片 / 概念预告",
        "universe": "多元宇宙",
        "status": "planned",
    },
}

CODEX_TYPE_MAP = {
    "神": "god",
    "妖": "demon",
    "异兽": "beast",
    "怪物": "monster",
    "异常实体": "anomaly",
    "军团单位": "legion",
    "原创角色": "character",
    "地点": "location",
    "神器": "artifact",
}


def parse_episode_dir(dirname: str) -> dict | None:
    """解析 episode 目录名，如 episode_01_烛龙睁眼"""
    match = re.match(r"episode_(\d+)_(.+)", dirname)
    if not match:
        return None
    return {
        "episode_number": int(match.group(1)),
        "slug": match.group(2),
        "dir_name": dirname,
    }


def read_file_safe(filepath: Path) -> str:
    """安全读取文件，文件不存在返回空字符串"""
    try:
        return filepath.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def extract_title_from_script(content: str) -> str:
    """从正式剧本中提取视频标题"""
    match = re.search(r"##\s*视频标题[^\n]*\n\*?\*?(.+?)\*?\*?", content)
    if match:
        return match.group(1).strip().strip("*").strip()
    match = re.search(r"#\s*(.+?)(?:\n|$)", content)
    if match:
        title = match.group(1).strip()
        if "山海经" not in title and len(title) < 50:
            return title
    return ""


def extract_hook_from_script(content: str) -> str:
    """从正式剧本中提取钩子"""
    match = re.search(r"开头3秒钩子.*?\n(?:.*?\n)*?(?:- \*\*[^*]+\*\*[：:]\s*(.+?)(?:\n|$))", content)
    if match:
        return match.group(1).strip()
    return ""


def extract_narration_from_script(content: str) -> str:
    """从正式剧本中提取完整旁白"""
    match = re.search(r"##\s*完整旁白\s*\n+```\n(.+?)```", content, re.DOTALL)
    if match:
        return match.group(1).strip()
    return ""


def sync_series_data(series_filter: str | None = None) -> list[dict]:
    """从视频项目目录同步系列数据"""
    series_list = []
    for series_dir_name in SERIES_ORDER:
        if series_filter and series_dir_name != series_filter:
            continue
        series_path = VIDEO_PROJECT_DIR / series_dir_name
        if not series_path.is_dir():
            continue

        meta = SERIES_META.get(series_dir_name, {})
        series_info = {
            "id": meta.get("id", series_dir_name),
            "dirName": series_dir_name,
            "title": meta.get("title", series_dir_name),
            "subtitle": meta.get("subtitle", ""),
            "category": meta.get("category", ""),
            "universe": meta.get("universe", ""),
            "status": meta.get("status", "planned"),
            "description": "",
            "visualStyle": "",
            "themes": [],
            "plannedEpisodes": 0,
            "currentEpisodes": 0,
            "episodes": [],
        }

        # 读取系列设定
        setting_file = series_path / "00_系列设定.md"
        if setting_file.exists():
            content = read_file_safe(setting_file)
            desc_match = re.search(r"系列定位[：:]\s*(.+?)(?:\n|$)", content)
            if desc_match:
                series_info["description"] = desc_match.group(1).strip()
            style_match = re.search(r"视觉风格[：:]\s*(.+?)(?:\n|$)", content)
            if style_match:
                series_info["visualStyle"] = style_match.group(1).strip()

        # 读取分集规划
        plan_file = series_path / "02_分集规划.md"
        if plan_file.exists():
            content = read_file_safe(plan_file)
            episode_count = len(re.findall(r"episode|第\s*\d+\s*集|\d+\.\s", content))
            if episode_count > 0:
                series_info["plannedEpisodes"] = max(episode_count, 1)

        # 扫描 episode 目录
        episodes = []
        for entry in sorted(series_path.iterdir()):
            if not entry.is_dir():
                continue
            ep_info = parse_episode_dir(entry.name)
            if not ep_info:
                continue
            series_info["currentEpisodes"] += 1

            # 检查10个标准文件
            standard_files = [
                "01_正式剧本.md", "02_分镜脚本.md", "03_AI绘图提示词.md",
                "04_AI视频提示词.md", "05_配音台词.md", "06_字幕文案.srt",
                "07_封面标题.md", "08_发布文案.md", "09_剪辑说明.md", "10_验收清单.md",
            ]
            file_status = {}
            for sf in standard_files:
                file_status[sf] = (entry / sf).exists()

            # 读取剧本提取关键信息
            script_path = entry / "01_正式剧本.md"
            script_content = read_file_safe(script_path)
            title = extract_title_from_script(script_content)
            hook = extract_hook_from_script(script_content)
            narration = extract_narration_from_script(script_content)

            # 推断主题
            subject = ep_info["slug"]
            subject_readable = subject

            ep_data = {
                "id": f"{series_info['id']}-{ep_info['episode_number']:02d}",
                "seriesId": series_info["id"],
                "episode": ep_info["episode_number"],
                "slug": ep_info["slug"],
                "title": title or subject_readable,
                "subject": subject_readable,
                "shortDescription": narration[:100] if narration else "",
                "hook": hook,
                "visualStyle": meta.get("visualStyle", "暗金国风电影感"),
                "duration": "35秒",
                "status": "completed" if all(file_status.values()) else "draft",
                "douyinUrl": "",
                "coverImage": "",
                "tags": [meta.get("category", ""), "山海经", "AI视频", "国风"],
                "releaseDate": "",
                "promptSummary": "",
                "filesComplete": sum(1 for v in file_status.values() if v),
                "filesTotal": len(standard_files),
            }
            episodes.append(ep_data)

        series_info["episodes"] = episodes
        series_list.append(series_info)

    return series_list


def generate_works_ts(series_data: list[dict]) -> str:
    """生成 works.ts 文件内容"""
    lines = [
        "// 自动生成于 " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "// 由 scripts/sync_web_data.py 生成",
        "// 请勿手动编辑此文件",
        "",
        "export interface Work {",
        "  id: string;",
        "  title: string;",
        "  series: string;",
        "  episode: number;",
        "  subject: string;",
        "  shortDescription: string;",
        "  hook: string;",
        "  visualStyle: string;",
        "  duration: string;",
        '  status: "completed" | "draft" | "planned";',
        "  douyinUrl: string;",
        "  coverImage: string;",
        "  tags: string[];",
        "  releaseDate: string;",
        "  promptSummary: string;",
        "}",
        "",
        "export const works: Work[] = [",
    ]

    for series in series_data:
        series_title = series["title"]
        for ep in series["episodes"]:
            ep_data = {
                "id": ep["id"],
                "title": ep["title"],
                "series": series_title,
                "episode": ep["episode"],
                "subject": ep["subject"],
                "shortDescription": ep["shortDescription"],
                "hook": ep["hook"],
                "visualStyle": ep["visualStyle"],
                "duration": ep["duration"],
                "status": ep["status"],
                "douyinUrl": ep["douyinUrl"],
                "coverImage": ep["coverImage"],
                "tags": ep["tags"],
                "releaseDate": ep["releaseDate"],
                "promptSummary": ep["promptSummary"],
            }
            lines.append(f"  {json.dumps(ep_data, ensure_ascii=False)},")

    lines.append("];")
    lines.append("")
    return "\n".join(lines)


def generate_series_ts(series_data: list[dict]) -> str:
    """生成 series.ts 文件内容"""
    lines = [
        "// 自动生成于 " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "// 由 scripts/sync_web_data.py 生成",
        "",
        "export interface Series {",
        "  id: string;",
        "  title: string;",
        "  subtitle: string;",
        "  category: string;",
        "  universe: string;",
        '  status: "active" | "planned" | "development";',
        "  description: string;",
        "  visualStyle: string;",
        "  themes: string[];",
        "  plannedEpisodes: number;",
        "  currentEpisodes: number;",
        "  riskLevel: string;",
        "  notes: string;",
        "}",
        "",
        "export const seriesList: Series[] = [",
    ]

    for s in series_data:
        series_entry = {
            "id": s["id"],
            "title": s["title"],
            "subtitle": s["subtitle"],
            "category": s["category"],
            "universe": s["universe"],
            "status": s["status"],
            "description": s["description"],
            "visualStyle": s["visualStyle"],
            "themes": s["themes"],
            "plannedEpisodes": s["plannedEpisodes"],
            "currentEpisodes": s["currentEpisodes"],
            "riskLevel": "低",
            "notes": "",
        }
        lines.append(f"  {json.dumps(series_entry, ensure_ascii=False)},")

    lines.append("];")
    lines.append("")
    return "\n".join(lines)


def generate_output_json(series_data: list[dict], output_path: Path) -> None:
    """输出 JSON 格式数据"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(series_data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] JSON 数据已输出到: {output_path}")


def write_web_data_files(series_data: list[dict]) -> None:
    """写入 web/src/data/ 目录下的 TypeScript 文件"""
    if not WEB_DATA_DIR.exists():
        print(f"[WARN] web/src/data/ 目录不存在，跳过 TS 文件生成")
        print(f"       请先创建 web 项目: cd web && npm create vite@latest . -- --template react-ts")
        return

    # 生成 works.ts
    works_content = generate_works_ts(series_data)
    works_path = WEB_DATA_DIR / "works.ts"
    works_path.write_text(works_content, encoding="utf-8")
    print(f"[OK] works.ts 已更新 ({len(series_data)} 个系列)")

    # 生成 series.ts
    series_content = generate_series_ts(series_data)
    series_path = WEB_DATA_DIR / "series.ts"
    series_path.write_text(series_content, encoding="utf-8")
    print(f"[OK] series.ts 已更新")

    # 统计信息
    total_eps = sum(len(s["episodes"]) for s in series_data)
    print(f"\n同步摘要:")
    print(f"  系列数: {len(series_data)}")
    print(f"  总集数: {total_eps}")
    for s in series_data:
        eps = s["episodes"]
        complete = sum(1 for e in eps if e["status"] == "completed")
        print(f"  {s['title']}: {len(eps)} 集 ({complete} 完成, {len(eps) - complete} 未完成)")


def main():
    parser = argparse.ArgumentParser(
        description="从视频项目目录同步数据到 web 前端数据文件"
    )
    parser.add_argument(
        "--series", type=str, default=None,
        help="仅同步指定系列 (如 001_山海经)"
    )
    parser.add_argument(
        "--output", type=str, default="ts", choices=["ts", "json", "both"],
        help="输出格式 (默认: ts)"
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="仅扫描不写入文件"
    )
    args = parser.parse_args()

    print("=" * 60)
    print("未央映像局 — 数据同步工具")
    print(f"项目根目录: {PROJECT_ROOT}")
    print(f"视频项目目录: {VIDEO_PROJECT_DIR}")
    print(f"运行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    if not VIDEO_PROJECT_DIR.exists():
        print("[ERROR] 07_视频项目/ 目录不存在")
        sys.exit(1)

    series_data = sync_series_data(args.series)

    if not series_data:
        print("[WARN] 未找到任何系列数据")
        if args.series:
            print(f"       指定的系列 '{args.series}' 不存在或为空")
        sys.exit(0)

    if args.dry_run:
        print("\n[Dry Run] 扫描结果:")
        for s in series_data:
            print(f"  {s['title']}: {s['currentEpisodes']}/{s['plannedEpisodes']} 集")
        return

    # 输出 JSON 到 outputs/
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = OUTPUT_DIR / f"web_data_sync_{timestamp}.json"
    generate_output_json(series_data, json_path)

    # 输出 TypeScript 到 web/src/data/
    if args.output in ("ts", "both"):
        write_web_data_files(series_data)

    print("\n同步完成。")


if __name__ == "__main__":
    main()
