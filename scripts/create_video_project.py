#!/usr/bin/env python3
"""
视频项目创建器
功能：根据系列名称和分集数量，自动创建标准视频项目文件夹结构
用法：python create_video_project.py --series "山海经" --episodes 10
      python create_video_project.py --series "东方志怪夜谈" --episodes 8 --start 11
"""

import os
import sys
import argparse
import json
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# 项目根目录
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO_PROJECTS_DIR = os.path.join(PROJECT_ROOT, "07_视频项目")
TEMPLATE_DIR = os.path.join(VIDEO_PROJECTS_DIR, "000_项目模板")
EPISODE_TEMPLATE_DIR = os.path.join(TEMPLATE_DIR, "episode_template")

# 系列级文件列表
SERIES_FILES = [
    "00_系列设定.md",
    "01_总剧本.md",
    "02_分集规划.md",
    "03_角色设定.md",
    "04_视觉风格.md",
    "05_统一提示词.md",
    "06_发布计划.md",
    "07_数据复盘.md",
]

# 每集标准文件列表
EPISODE_FILES = [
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

# 默认模板内容 - 系列设定
SERIES_TEMPLATES = {
    "00_系列设定.md": """# {series_name} — 系列设定

> 创建时间：{date}
> 所属账号：未央映像局

---

## 基本信息

| 项目 | 内容 |
|------|------|
| 系列全称 | {series_name} |
| 系列定位 | （填写） |
| 世界观设定 | （填写） |
| 叙事方式 | （填写） |
| 单集时长 | 20-45秒 |
| 总集数 | {episode_count}集 |
| 目标平台 | 抖音 9:16竖屏 |
| 视觉风格 | （填写） |

---

## 内容红线

- 不血腥
- 不擦边
- 不宗教敏感
- 不涉及近现代人物
- 全部AI生成，不使用影视素材

---

## 统一元素

- 每集结尾：未央映像局 标记
- 系列标识：（填写）
""",

    "01_总剧本.md": """# {series_name} — 总剧本

> 系列叙事总纲

---

## 系列概述

（填写100-200字系列概述）

---

## 叙事弧线

| 阶段 | 集数 | 功能 |
|------|------|------|
| 建立期 | 第1-3集 | 视觉震撼，建立世界观 |
| 深化期 | 第4-6集 | 世界观深化，情绪升级 |
| 高潮期 | 第7-9集 | 情绪高点，叙事突破 |
| 收束期 | 第10集 | 系列收束，悬念留下 |

---

## 贯穿元素

- 元素1：
- 元素2：
- 元素3：

---

## 统一旁白风格

- 短句。极短。
- 电影预告片节奏。
- 不解释。只呈现。
- 留白比说满更重要。
""",

    "02_分集规划.md": """# {series_name} — 分集规划

| 集数 | 标题 | 主题 | 30字梗概 | 3秒钩子 | 核心视觉 | 情绪 | 时长 | 难度 | 爆款潜力 | 是否首发 | 备注 |
|------|------|------|----------|----------|----------|------|------|------|----------|----------|------|
{episode_rows}
""",
}


def get_next_series_number():
    """获取下一个系列编号"""
    if not os.path.exists(VIDEO_PROJECTS_DIR):
        return 1

    existing = [
        d for d in os.listdir(VIDEO_PROJECTS_DIR)
        if os.path.isdir(os.path.join(VIDEO_PROJECTS_DIR, d))
        and d[0].isdigit() and len(d) >= 3
    ]
    if not existing:
        return 1

    numbers = []
    for d in existing:
        try:
            numbers.append(int(d[:3]))
        except ValueError:
            pass
    return max(numbers) + 1 if numbers else 1


def get_episode_name(index, title_hint=None):
    """根据索引获取默认分集名称或使用提示"""
    if title_hint:
        return title_hint
    return f"第{index}集"


def create_series(series_name, episode_count, start_episode=1):
    """创建系列文件夹和系列级文件"""
    series_num = get_next_series_number()
    series_dir_name = f"{series_num:03d}_{series_name}"
    series_dir = os.path.join(VIDEO_PROJECTS_DIR, series_dir_name)

    if os.path.exists(series_dir):
        print(f"⚠️ 系列目录已存在: {series_dir}")
        overwrite = input("是否覆盖系列级文件？(y/N): ").strip().lower()
        if overwrite != 'y':
            print("已取消。")
            return None
    else:
        os.makedirs(series_dir)

    # 创建系列级文件
    date_str = datetime.now().strftime("%Y-%m-%d")
    episode_rows = "\n".join(
        f"| {i} | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 | {'是' if i == 1 else '否'} | |"
        for i in range(start_episode, start_episode + episode_count)
    )

    for filename in SERIES_FILES:
        filepath = os.path.join(series_dir, filename)
        if os.path.exists(filepath):
            print(f"  ⏭ 已存在，跳过: {filename}")
            continue

        template = SERIES_TEMPLATES.get(filename, "")
        if template:
            content = template.format(
                series_name=series_name,
                date=date_str,
                episode_count=episode_count,
                episode_rows=episode_rows,
            )
        else:
            content = f"# {series_name} — {filename.replace('.md', '').replace('_', ' ')}\n\n> 待填写\n"

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✅ {filename}")

    print(f"\n📁 系列目录: {series_dir}")
    print(f"📄 已创建 {len(SERIES_FILES)} 个系列级文件")
    return series_dir


def create_episode(series_identifier, episode_index, title_hint=None):
    """在指定系列下创建单集文件夹和文件"""
    # 找到系列目录
    if series_identifier.startswith("0") and "_" in series_identifier[:4]:
        series_dir_name = series_identifier
    else:
        # 搜索匹配的系列
        for d in os.listdir(VIDEO_PROJECTS_DIR):
            if d[4:] == series_identifier or series_identifier in d:
                series_dir_name = d
                break
        else:
            print(f"❌ 未找到系列: {series_identifier}")
            print(f"   可用系列: {[d for d in os.listdir(VIDEO_PROJECTS_DIR) if d[0].isdigit()]}")
            return None

    series_dir = os.path.join(VIDEO_PROJECTS_DIR, series_dir_name)
    if not os.path.exists(series_dir):
        print(f"❌ 系列目录不存在: {series_dir}")
        return None

    # 生成分集文件夹名
    ep_name = title_hint if title_hint else f"第{episode_index}集"
    ep_dir_name = f"episode_{episode_index:02d}_{ep_name}"
    ep_dir = os.path.join(series_dir, ep_dir_name)

    if os.path.exists(ep_dir):
        print(f"⚠️ 分集目录已存在: {ep_dir}")
        overwrite = input("是否覆盖分集文件？(y/N): ").strip().lower()
        if overwrite != 'y':
            print("已取消。")
            return None
    else:
        os.makedirs(ep_dir)

    # 创建分集文件
    created = 0
    for filename in EPISODE_FILES:
        filepath = os.path.join(ep_dir, filename)
        if os.path.exists(filepath):
            print(f"  ⏭ 已存在，跳过: {filename}")
            continue

        ext = os.path.splitext(filename)[1]
        if ext == '.srt':
            content = f"1\n00:00:00,000 --> 00:00:03,000\n（字幕待填写）\n\n"
        else:
            title_clean = filename.replace('.md', '').replace('_', ' ')
            content = f"# {ep_name} — {title_clean}\n\n> 系列：{series_dir_name}\n> 创建时间：{datetime.now().strftime('%Y-%m-%d')}\n\n（待填写）\n"

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        created += 1

    print(f"\n📁 分集目录: {ep_dir}")
    print(f"📄 已创建 {created} 个文件")
    return ep_dir


def batch_create_episodes(series_identifier, start_index, count, title_hints=None):
    """批量创建分集"""
    if title_hints is None:
        title_hints = {}

    created = []
    for i in range(count):
        ep_index = start_index + i
        hint = title_hints.get(ep_index)
        result = create_episode(series_identifier, ep_index, hint)
        if result:
            created.append(result)

    print(f"\n✅ 批量创建完成: {len(created)}/{count} 个分集")
    return created


def main():
    parser = argparse.ArgumentParser(description='视频项目创建器 - 未央映像局')
    subparsers = parser.add_subparsers(dest='command', help='子命令')

    # 创建系列
    series_parser = subparsers.add_parser('series', help='创建新系列')
    series_parser.add_argument('--name', '-n', required=True, help='系列名称（如：山海经）')
    series_parser.add_argument('--episodes', '-e', type=int, default=10, help='分集数量（默认10）')
    series_parser.add_argument('--start', '-s', type=int, default=1, help='起始集数（默认1）')

    # 创建单集
    ep_parser = subparsers.add_parser('episode', help='创建单集')
    ep_parser.add_argument('--series', '-s', required=True, help='系列标识（如：001_山海经）')
    ep_parser.add_argument('--index', '-i', type=int, required=True, help='分集编号')
    ep_parser.add_argument('--title', '-t', help='分集标题')

    # 批量创建分集
    batch_parser = subparsers.add_parser('batch', help='批量创建分集')
    batch_parser.add_argument('--series', '-s', required=True, help='系列标识')
    batch_parser.add_argument('--start', type=int, required=True, help='起始集数')
    batch_parser.add_argument('--count', '-c', type=int, required=True, help='创建数量')
    batch_parser.add_argument('--titles', nargs='+', help='分集标题列表（按顺序）')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    print(f"🎬 未央映像局 — 视频项目创建器")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    if args.command == 'series':
        create_series(args.name, args.episodes, args.start)
    elif args.command == 'episode':
        create_episode(args.series, args.index, args.title)
    elif args.command == 'batch':
        titles_dict = {}
        if args.titles:
            for i, t in enumerate(args.titles):
                titles_dict[args.start + i] = t
        batch_create_episodes(args.series, args.start, args.count, titles_dict)


if __name__ == "__main__":
    main()
