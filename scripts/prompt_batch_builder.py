#!/usr/bin/env python3
"""
AI视频提示词批量构建器
用途：把分镜表转换为各工具的AI视频提示词表格（通义万相/即梦AI/可灵AI）
运行命令：python prompt_batch_builder.py
输出：outputs/prompts_batch_时间戳.csv
"""

import csv
import os
import sys
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


# ============================================================
# 配置区：修改这里填入你的分镜数据
# ============================================================

# 示例分镜数据（每行一个镜头）
STORYBOARD = [
    {
        "shot": 1,
        "duration": 3,
        "description": "九尾狐九条尾巴猛然展开，火焰特效",
        "subject": "九尾狐",
        "scene": "青丘山，云雾缭绕，月光",
        "action": "九条尾巴缓缓展开如同火焰升腾",
        "camera": "正面缓慢推进至特写",
        "lighting": "月光从上方倾泻，冷色调",
        "color": "银白+暗蓝为主，尾巴带火焰橙红",
        "style": "暗黑史诗国风，水墨感",
        "mood": "神秘、庄严、震撼",
        "quality": "8K，超精细，毛发细节",
    },
    {
        "shot": 2,
        "duration": 5,
        "description": "九尾狐站立山巅全景",
        "subject": "九尾狐，体型巨大",
        "scene": "青丘山巅，星空背景，远处有群山",
        "action": "九尾狐昂首站立，尾巴在身后缓慢飘动",
        "camera": "低角度仰拍缓慢上升",
        "lighting": "月光+星光，侧逆光勾勒轮廓",
        "color": "深邃蓝黑，银色月光点缀",
        "style": "电影级史诗国风",
        "mood": "神圣、宏大、令人敬畏",
        "quality": "8K，宽银幕构图",
    },
    {
        "shot": 3,
        "duration": 4,
        "description": "九尾狐眼睛特写",
        "subject": "九尾狐的眼睛",
        "scene": "面部特写",
        "action": "眼中有光芒流转，瞳孔收缩",
        "camera": "极缓慢推进至眼睛大特写",
        "lighting": "眼中反射月光，微光",
        "color": "琥珀色瞳孔，周围暗调",
        "style": "电影级特写，超写实",
        "mood": "凝视感，仿佛在看你",
        "quality": "8K，虹膜纹理清晰",
    },
]

# ============================================================
# 提示词构建函数
# ============================================================


def build_tongyi_prompt(shot):
    """构建通义万相提示词（中文，偏国风）"""
    return (
        f"{shot['subject']}，{shot['scene']}，{shot['action']}。"
        f"{shot['style']}，{shot['lighting']}，{shot['color']}。"
        f"{shot['mood']}氛围，{shot['quality']}。"
    )


def build_jimeng_prompt(shot):
    """构建即梦AI提示词（中文，偏运镜）"""
    return (
        f"{shot['subject']}，{shot['scene']}，{shot['action']}。"
        f"{shot['style']}风格，{shot['lighting']}，{shot['color']}色调。"
        f"镜头{shot['camera']}，{shot['mood']}氛围。"
        f"{shot['quality']}画质，画面稳定无抖动无畸变。"
    )


def build_kling_prompt(shot):
    """构建可灵AI提示词（中文，偏电影感+物理）"""
    return (
        f"{shot['subject']}，位于{shot['scene']}。"
        f"{shot['action']}。"
        f"电影级画质，{shot['style']}。"
        f"{shot['lighting']}，{shot['color']}。"
        f"镜头{shot['camera']}。"
        f"{shot['quality']}，物理运动真实自然，无穿模。"
        f"{shot['mood']}。"
    )


def build_runway_prompt(shot):
    """构建Runway提示词（英文，电影术语）"""
    return (
        f"{shot['subject']}, {shot['scene']}. "
        f"{shot['action']}. "
        f"Cinematic {shot['style']} aesthetic. "
        f"{shot['lighting']}, {shot['color']} color palette. "
        f"Camera {shot['camera']}. "
        f"{shot['quality']}, {shot['mood']} atmosphere. "
        f"Stable footage, no morphing artifacts."
    )


def build_batch_csv(storyboard, output_dir="outputs"):
    """批量构建所有工具的提示词并导出CSV"""
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/prompts_batch_{timestamp}.csv"

    fieldnames = [
        "镜号",
        "时长(秒)",
        "画面描述",
        "通义万相提示词",
        "即梦AI提示词",
        "可灵AI提示词",
        "Runway提示词(英文)",
    ]

    rows = []
    for shot in storyboard:
        rows.append({
            "镜号": shot["shot"],
            "时长(秒)": shot["duration"],
            "画面描述": shot["description"],
            "通义万相提示词": build_tongyi_prompt(shot),
            "即梦AI提示词": build_jimeng_prompt(shot),
            "可灵AI提示词": build_kling_prompt(shot),
            "Runway提示词(英文)": build_runway_prompt(shot),
        })

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"✅ 已生成 {len(rows)} 个镜头的提示词")
    print(f"📁 保存到: {filename}")
    print(f"📊 覆盖工具: 通义万相、即梦AI、可灵AI、Runway")

    # 打印第一个镜头作为预览
    print("\n📋 预览（镜号1 — 即梦AI）：")
    print(f"  {rows[0]['即梦AI提示词'][:80]}...")

    return filename


def export_single_format(storyboard, tool="jimeng", output_dir="outputs"):
    """导出单一工具的提示词列表"""
    builders = {
        "tongyi": ("通义万相", build_tongyi_prompt),
        "jimeng": ("即梦AI", build_jimeng_prompt),
        "kling": ("可灵AI", build_kling_prompt),
        "runway": ("Runway", build_runway_prompt),
    }

    if tool not in builders:
        print(f"❌ 未知工具: {tool}，可选: {list(builders.keys())}")
        return None

    tool_name, builder = builders[tool]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/prompts_{tool}_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# {tool_name} 提示词列表\n")
        f.write(f"# 生成时间: {datetime.now()}\n\n")
        for shot in storyboard:
            f.write(f"## 镜号 {shot['shot']} ({shot['duration']}秒)\n")
            f.write(f"{builder(shot)}\n\n")

    print(f"✅ {tool_name} 提示词已导出")
    print(f"📁 保存到: {filename}")
    return filename


def main():
    print("🎬 AI视频提示词批量构建器")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    # 生成CSV表格（包含所有工具）
    build_batch_csv(STORYBOARD)

    # 单独导出即梦AI提示词（当前主用工具）
    export_single_format(STORYBOARD, "jimeng")

    print("\n💡 提示：")
    print("  - 修改 STORYBOARD 列表填入你自己的分镜数据")
    print("  - 使用 export_single_format(storyboard, 'kling') 导出可灵专用")
    print("  - 每个镜头可添加更多字段（负面提示词等）")


if __name__ == "__main__":
    main()
