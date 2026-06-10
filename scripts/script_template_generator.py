#!/usr/bin/env python3
"""
短视频脚本模板生成器
用途：根据选题信息自动生成标准化的短视频脚本Markdown模板
运行命令：python script_template_generator.py
输出：outputs/script_选题名称_时间戳.md
"""

import os
import sys
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


# ============================================================
# 配置区
# ============================================================

TOPIC = {
    "title": "AI还原了山海经里的九尾狐",
    "column": "山海异兽志",
    "duration": 35,
    "target_audience": "18-35岁全性别",
    "emotion": "震撼+颠覆认知",
    "hook": "你以为九尾狐长这样？错了。",
}

# ============================================================
# 分镜模板字段
# ============================================================

SHOT_FIELDS = [
    "镜号",
    "时长(秒)",
    "画面描述",
    "AI绘图提示词(通义万相)",
    "AI视频提示词(即梦AI)",
    "镜头运动",
    "音效建议",
    "字幕文案",
]


def generate_script_markdown(topic):
    """根据选题信息生成脚本Markdown"""
    lines = []

    lines.append(f"# {topic['title']}")
    lines.append("")
    lines.append("## 基本信息")
    lines.append("")
    lines.append("| 项目 | 内容 |")
    lines.append("|------|------|")
    lines.append(f"| 标题 | {topic['title']} |")
    lines.append(f"| 视频时长 | {topic['duration']}秒 |")
    lines.append(f"| 栏目 | {topic['column']} |")
    lines.append(f"| 目标用户 | {topic['target_audience']} |")
    lines.append(f"| 情绪价值 | {topic['emotion']} |")
    lines.append("")
    lines.append("## 开头3秒钩子")
    lines.append("")
    lines.append(f"> 【画面】待设计")
    lines.append(f"> 【字幕】{topic['hook']}")
    lines.append("")
    lines.append("## 旁白全文")
    lines.append("")
    lines.append("```")
    lines.append("（在此编写旁白文案，按镜头分段）")
    lines.append("```")
    lines.append("")
    lines.append("## 分镜表")
    lines.append("")
    # 表头
    lines.append("| " + " | ".join(SHOT_FIELDS) + " |")
    lines.append("|" + "|".join(["------"] * len(SHOT_FIELDS)) + "|")

    # 默认8个镜头
    for i in range(1, 9):
        row = [str(i), "", "", "", "", "", "", ""]
        lines.append("| " + " | ".join(row) + " |")

    lines.append("")
    lines.append("## BGM建议")
    lines.append("")
    lines.append("```")
    lines.append("主BGM：（在此填写曲风/参考曲目）")
    lines.append("备选：")
    lines.append("```")
    lines.append("")
    lines.append("## 封面标题")
    lines.append("")
    lines.append("```")
    lines.append(f"大字：{topic['title'].split('：')[-1] if '：' in topic['title'] else topic['title'][:6]}")
    lines.append("小字：（副标题）")
    lines.append("配色：（建议配色方案）")
    lines.append("```")
    lines.append("")
    lines.append("## 发布文案")
    lines.append("")
    lines.append("```")
    lines.append("（在此编写抖音发布文案，3-5行，带emoji）")
    lines.append("```")
    lines.append("")
    lines.append("## 话题标签")
    lines.append("")
    lines.append("```")
    lines.append("#山海经 #AI视频 #国风美学 #中国神话")
    lines.append("```")
    lines.append("")
    lines.append("## 制作备忘")
    lines.append("")
    lines.append("- [ ] AI标识已开启")
    lines.append("- [ ] 配音已录制")
    lines.append("- [ ] 字幕已校对")
    lines.append("- [ ] BGM已确认版权")
    lines.append("- [ ] 发布文案已准备")
    lines.append("- [ ] 话题标签已确认")

    return "\n".join(lines)


def save_script(content, topic_title, output_dir="outputs"):
    """保存脚本到文件"""
    os.makedirs(output_dir, exist_ok=True)

    # 清理文件名
    safe_title = topic_title.replace("/", "_").replace("：", "_").replace("？", "")[:30]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/script_{safe_title}_{timestamp}.md"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ 脚本模板已生成")
    print(f"📁 保存到: {filename}")
    return filename


def batch_generate(topics, output_dir="outputs"):
    """批量生成多个选题的脚本模板"""
    generated = []
    for topic in topics:
        content = generate_script_markdown(topic)
        filepath = save_script(content, topic["title"], output_dir)
        generated.append(filepath)
    print(f"\n✅ 共生成 {len(generated)} 个脚本模板")
    return generated


def main():
    print("🎬 短视频脚本模板生成器")
    print("=" * 50)

    # 单条生成
    content = generate_script_markdown(TOPIC)
    save_script(content, TOPIC["title"])

    print("\n💡 提示：")
    print("  - 修改 TOPIC 字典可自定义选题信息")
    print("  - 使用 batch_generate() 函数可批量生成")
    print("  - 生成的Markdown可直接用Typora/VS Code编辑")

    # 演示批量生成
    print("\n📋 如需批量生成，可参考以下示例代码：")
    print("""
    topics = [
        {"title": "选题1", "column": "山海异兽志", "duration": 35, ...},
        {"title": "选题2", "column": "历史名场面", "duration": 50, ...},
    ]
    batch_generate(topics)
    """)


if __name__ == "__main__":
    main()
