#!/usr/bin/env python3
"""
竞品账号分析模板生成器
用途：生成竞品账号分析模板（CSV表格 + Markdown分析框架）
运行命令：python competitor_analysis_template.py
输出：outputs/competitor_template.csv + outputs/competitor_analysis_框架.md
"""

import csv
import os
import sys
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


# ============================================================
# 配置区：修改这里添加/修改竞品列表
# ============================================================

COMPETITORS = [
    {
        "账号名称": "示例账号1",
        "账号ID": "example_id_1",
        "平台": "抖音",
        "粉丝数": "待填写",
        "赛道": "国风AI",
        "内容类型": "山海经神兽",
        "更新频率": "待填写",
        "平均播放": "待填写",
        "平均点赞": "待填写",
        "平均评论": "待填写",
        "内容特点": "待填写",
        "画面风格": "待填写",
        "使用工具(推测)": "待填写",
        "标题风格": "待填写",
        "钩子类型": "待填写",
        "变现方式": "待填写",
        "优势": "待填写",
        "劣势": "待填写",
        "可借鉴点": "待填写",
        "备注": "",
    },
]

# ============================================================
# 竞品分析CSV字段
# ============================================================

COMPETITOR_FIELDS = [
    "分析日期",
    "账号名称",
    "账号ID/链接",
    "平台",
    "粉丝数",
    "获赞总数",
    "视频总数",
    "赛道",
    "内容类型",
    "账号定位一句话",
    "更新频率",
    "最近30天发布数",
    "近30天平均播放",
    "近30天平均点赞",
    "近30天平均评论",
    "最高播放视频标题",
    "最高播放量",
    "内容结构(前3秒/中段/结尾)",
    "画面风格",
    "使用AI工具(推测)",
    "标题风格特点",
    "钩子类型(认知反差/悬念/数字/痛点)",
    "话题标签策略",
    "发布时间规律",
    "是否真人出镜",
    "是否AI标注",
    "变现方式",
    "互动风格",
    "粉丝画像(推测)",
    "核心优势(3点)",
    "核心劣势(3点)",
    "可借鉴点(按优先级)",
    "避坑点",
    "综合评分(1-10)",
    "是否重点跟踪",
    "备注",
]


def create_competitor_csv(output_dir="outputs"):
    """创建竞品追踪CSV表格"""
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/competitor_tracker_{timestamp}.csv"

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=COMPETITOR_FIELDS)
        writer.writeheader()
        # 写入示例行
        for comp in COMPETITORS:
            row = {field: comp.get(field, "") for field in COMPETITOR_FIELDS}
            row["分析日期"] = datetime.now().strftime("%Y-%m-%d")
            writer.writerow(row)

    print(f"✅ 竞品追踪CSV已生成")
    print(f"📁 保存到: {filename}")
    return filename


def create_analysis_framework(output_dir="outputs"):
    """创建竞品分析框架Markdown"""
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/competitor_analysis_framework_{timestamp}.md"

    content = f"""# 竞品分析框架

> 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
> 账号：墨言视界 | 主赛道：AI国风神话+历史文化

---

## 一、竞品筛选标准

### 需要跟踪的竞品类型

1. **直接竞品**：同赛道（国风AI/历史AI），粉丝量级相近或稍高
2. **标杆竞品**：同赛道头部账号（10万+粉丝），学习目标
3. **跨界竞品**：不同赛道但AI视频形式类似，可借鉴表现手法

### 竞品发现方法

- 抖音搜索：AI视频、山海经、国风AI、AI历史
- 对标账号的"关注列表"和"推荐关注"
- 巨量算数 - 达人搜索
- 抖音热点宝 - 相关视频推荐
- 小红书/B站搜索同赛道账号

---

## 二、单账号深度分析模板

### 账号：[名称]

#### 基本信息
| 项目 | 内容 |
|------|------|
| 粉丝数 | |
| 总获赞 | |
| 视频总数 | |
| 起号时间(推测) | |
| 更新频率 | |
| 账号定位 | |

#### 内容分析
| 分析维度 | 发现 |
|----------|------|
| 主要栏目/内容类型 | |
| 视频时长范围 | |
| 前3秒钩子模式 | |
| 内容结构公式 | |
| 画面风格特点 | |
| AI工具(推测) | |
| BGM风格 | |
| 配音风格 | |

#### 数据表现（最近10条）
| 指标 | 平均 | 最高 | 最低 |
|------|------|------|------|
| 播放量 | | | |
| 点赞 | | | |
| 评论 | | | |
| 收藏 | | | |
| 转发 | | | |

#### 爆款拆解（播放最高的3条）
- 标题特点
- 内容结构
- 情绪曲线
- 评论区反馈
- 为什么爆？

#### 可借鉴清单（优先级排序）
1.
2.
3.

#### 避坑清单
1.
2.

---

## 三、竞品横向对比表

| 维度 | 竞品A | 竞品B | 竞品C | 墨言视界(我) |
|------|-------|-------|-------|-------------|
| 粉丝数 | | | | |
| 内容类型 | | | | |
| 画面质量 | | | | |
| 更新频率 | | | | |
| 标题能力 | | | | |
| 互动率 | | | | |
| 差异化优势 | | | | |

---

## 四、赛道机会点分析

### 竞品都在做但没做好的
1.
2.

### 竞品没在做但值得尝试的
1.
2.

### 我们可以建立的壁垒
1. 计算机专业背景 → 技术视角的差异化解读
2.
3.

---

## 五、本周竞品动态追踪

| 日期 | 竞品 | 新发布内容 | 数据表现 | 值得关注的点 |
|------|------|-----------|----------|-------------|
| | | | | |
| | | | | |
| | | | | |

---

## 六、竞品分析频率建议

| 分析类型 | 频率 | 耗时 |
|----------|------|------|
| 快速浏览对标账号新内容 | 每天 | 10分钟 |
| 深度拆解1个竞品 | 每周 | 30分钟 |
| 竞品横向对比更新 | 每两周 | 1小时 |
| 赛道趋势分析 | 每月 | 2小时 |

---

> 使用 `competitor_analysis_template.py` 生成CSV表格进行系统化追踪
"""

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ 竞品分析框架Markdown已生成")
    print(f"📁 保存到: {filename}")
    return filename


def main():
    print("🔍 竞品分析模板生成器")
    print("=" * 50)

    create_competitor_csv()
    create_analysis_framework()

    print(f"\n📊 共生成 {len(COMPETITOR_FIELDS)} 个分析字段")
    print(f"📋 预设 {len(COMPETITORS)} 个竞品占位（请在CSV中修改为真实竞品）")

    print("\n💡 使用步骤：")
    print("  1. 打开生成的CSV文件")
    print("  2. 将示例行替换为真实竞品信息")
    print("  3. 每周更新一次数据")
    print("  4. 使用 analysis_framework.md 做深度拆解")

    print("\n🔗 竞品发现工具推荐：")
    print("  - 巨量算数: https://trendinsight.oceanengine.com/")
    print("  - 抖音热点宝: 抖音App内搜索")
    print("  - 蝉妈妈: https://www.chanmama.com/")
    print("  - 飞瓜数据: https://www.feigua.cn/")


if __name__ == "__main__":
    main()
