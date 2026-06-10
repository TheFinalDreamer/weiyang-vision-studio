#!/usr/bin/env python3
"""
单集快速创建器
功能：在指定系列下创建单集episode文件夹，并自动生成10个标准文件的完整模板
用法：python create_episode.py --series "001_山海经" --episode 11 --title "刑天舞干戚"
"""

import os
import sys
import argparse
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO_PROJECTS_DIR = os.path.join(PROJECT_ROOT, "07_视频项目")

EPISODE_FILES = {
    "01_正式剧本.md": """# {ep_title} — 正式剧本

> 系列：{series_name}
> 创建时间：{date}

---

## 视频标题

{ep_title}

## 推荐标题版本（5个）

1.
2.
3.
4.
5.

## 视频时长

秒

## 视频定位

（一句话）

## 开头3秒钩子

【画面】


【字幕】


## 完整旁白

```

```

## 情绪节奏

| 段落 | 时间 | 情绪 |
|------|------|------|
| 开场 | 0-3s | |
| 展开 | 3-Xs | |
| 高潮 | X-Ys | |
| 收尾 | Y-ENDs | |

## 分段结构

1. （0-X秒）
2. （X-Y秒）
3. （Y-Z秒）

## 画面总风格


## 结尾互动问题


## 适合发布的文案方向


## 风险检查

- [ ] 不涉及近现代人物
- [ ] 不涉及宗教敏感
- [ ] 不血腥不擦边
- [ ] 全部AI生成无版权问题
""",

    "02_分镜脚本.md": """# {ep_title} — 分镜脚本

| 镜号 | 时长 | 画面内容 | 景别 | 运镜 | 主体 | 场景 | 光线 | 情绪 | 旁白对应句 | 音效 | BGM变化 | 剪辑备注 | 生成难度 |
|------|------|----------|------|------|------|------|------|------|-----------|------|---------|----------|----------|
| 1 | 3s | | | | | | | | | | | | ★★☆ |
| 2 | | | | | | | | | | | | | |
| 3 | | | | | | | | | | | | | |
| 4 | | | | | | | | | | | | | |
| 5 | | | | | | | | | | | | | |
| 6 | | | | | | | | | | | | | |
| 7 | | | | | | | | | | | | | |
| 8 | | | | | | | | | | | | | |

> 建议6-10个镜头，多用远景/特写/慢推/俯拍/轮廓光，避免复杂打斗
""",

    "03_AI绘图提示词.md": """# {ep_title} — AI绘图提示词

> 统一风格前缀：dark golden Chinese mythic cinema, ancient ink painting aesthetic, epic fantasy, dramatic lighting, volumetric fog, ultra detailed, cinematic composition, vertical 9:16

| 镜号 | 中文提示词 | 英文提示词 | 画幅 | 主体 | 场景 | 风格 | 光线 | 色彩 | 细节 | 禁止项 | 推荐工具 |
|------|-----------|-----------|------|------|------|------|------|------|------|--------|----------|
| 1 | | | 9:16 | | | | | | | | 即梦AI |
| 2 | | | 9:16 | | | | | | | | |
| 3 | | | 9:16 | | | | | | | | |
| 4 | | | 9:16 | | | | | | | | |
| 5 | | | 9:16 | | | | | | | | |
| 6 | | | 9:16 | | | | | | | | |
| 7 | | | 9:16 | | | | | | | | |
| 8 | | | 9:16 | | | | | | | | |

> 统一禁止项：low quality, blurry, extra limbs, deformed body, bad anatomy, duplicate heads, text, watermark, logo, modern buildings, cartoonish style, childish style
""",

    "04_AI视频提示词.md": """# {ep_title} — AI视频提示词

> 适配工具：可灵AI / 即梦AI / 海螺AI

| 镜号 | 中文视频提示词 | 英文视频提示词 | 镜头运动 | 主体动作 | 环境动态 | 光影变化 | 时长 | 推荐工具 | 首帧说明 | 尾帧说明 | 稳定性建议 | 禁止项 |
|------|--------------|--------------|----------|----------|----------|----------|------|----------|----------|----------|------------|--------|
| 1 | | | | | | | 3s | | | | | |
| 2 | | | | | | | | | | | | |
| 3 | | | | | | | | | | | | |
| 4 | | | | | | | | | | | | |
| 5 | | | | | | | | | | | | |
| 6 | | | | | | | | | | | | |
| 7 | | | | | | | | | | | | |
| 8 | | | | | | | | | | | | |

> 要求：每镜头一个主动作，慢速电影感运镜，可直接复制使用
""",

    "05_配音台词.md": """# {ep_title} — 配音台词

## 旁白全文

```

```

## 配音标注

| 段落 | 文本 | 语速 | 停顿 | 情绪 | 重音 |
|------|------|------|------|------|------|
| 1 | | 正常 | / | | 【】 |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |

**总时长控制：**  秒

**推荐配音：** 剪映AI配音 — 「解说男声」或「磁性男声」
""",

    "06_字幕文案.srt": """1
00:00:00,000 --> 00:00:03,000
字幕待填写

2
00:00:03,000 --> 00:00:06,000
字幕待填写

""",

    "07_封面标题.md": """# {ep_title} — 封面标题

## 10个封面标题（≤14字）

1.
2.
3.
4.
5.
6.
7.
8.
9.
10.

## 推荐封面画面


## 配色方案

- 主色：
- 辅色：
- 字体颜色：
""",

    "08_发布文案.md": """# {ep_title} — 发布文案

## 5个抖音标题

1.
2.
3.
4.
5.

## 5个发布文案

1.
```

```

2.
```

```

3.
```

```

4.
```

```

5.
```

```

## 3组话题标签

**组1（精选）：**


**组2（扩展）：**


**组3（长尾）：**


## 评论区置顶文案


## 引导关注语


## 发布时间建议

推荐：19:00-20:00
备选：12:00-13:00
""",

    "09_剪辑说明.md": """# {ep_title} — 剪辑说明

## 基本参数

| 项目 | 设置 |
|------|------|
| 视频比例 | 9:16 |
| 分辨率 | 1080P |
| 帧率 | 24fps |
| 码率 | 8Mbps+ |

## 镜头顺序表

| 顺序 | 镜头 | 时长 | 转场 |
|------|------|------|------|
| 1 | 镜头1 | 3s | — |
| 2 | | | 硬切 |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | 淡出 |

## BGM建议


## 音效建议


## 字幕样式

| 项目 | 设置 |
|------|------|
| 字体 | 思源黑体/站酷文艺体 |
| 位置 | 画面下方1/3处 |
| 大小 | 适中（抖音安全区内） |
| 颜色 | 白色+深色描边 |
| 出现方式 | 逐句出现 |

## 封面建议


## 导出参数

- 格式：MP4 (H.264)
- 分辨率：1080×1920
- 帧率：24fps
- 码率：8-12Mbps

## 剪映操作建议

1. 导入所有AI视频素材
2. 按镜头顺序排列
3. 添加配音（文本朗读）
4. 自动识别字幕并校对
5. 添加BGM（音量调至-12dB以下）
6. 添加音效
7. 整体调色（对比度+10%，饱和度-5%）
8. 添加片尾Logo
9. 导出检查
""",

    "10_验收清单.md": """# {ep_title} — 验收清单

## 发布前检查

- [ ] **黑边检查**：画面是否填满9:16？有无黑边？
- [ ] **水印检查**：是否去除了AI工具水印？（保留未央映像局标记）
- [ ] **错字检查**：字幕是否有错别字？
- [ ] **安全区检查**：字幕是否在抖音安全区内？
- [ ] **画面稳定**：AI视频是否有严重闪烁/抖动/畸变？
- [ ] **前3秒钩子**：前3秒是否足够抓人？
- [ ] **标题强度**：标题是否足够吸引点击？
- [ ] **侵权检查**：是否使用了非AI生成的影视/图片素材？
- [ ] **AI标注**：发布时是否开启了「内容由AI生成」标识？
- [ ] **账号定位**：内容是否符合「未央映像局」调性？
- [ ] **工程文件**：剪映项目文件是否已保存？
- [ ] **数据登记**：是否在数据复盘表中登记了本条视频？

## 全部通过方可发布
""",
}


def find_series_dir(series_identifier):
    """查找系列目录"""
    if not os.path.exists(VIDEO_PROJECTS_DIR):
        return None

    # 直接匹配（如001_山海经）
    target = os.path.join(VIDEO_PROJECTS_DIR, series_identifier)
    if os.path.isdir(target):
        return target

    # 模糊匹配
    for d in os.listdir(VIDEO_PROJECTS_DIR):
        full = os.path.join(VIDEO_PROJECTS_DIR, d)
        if os.path.isdir(full) and series_identifier in d:
            return full

    return None


def create_episode(series_identifier, episode_index, title):
    """创建单集"""
    series_dir = find_series_dir(series_identifier)
    if not series_dir:
        print(f"❌ 未找到系列: {series_identifier}")
        existing = [d for d in os.listdir(VIDEO_PROJECTS_DIR)
                    if os.path.isdir(os.path.join(VIDEO_PROJECTS_DIR, d)) and d[0].isdigit()]
        print(f"   可用系列: {existing}")
        return None

    series_name = os.path.basename(series_dir)[4:]  # 去掉编号前缀
    ep_dir_name = f"episode_{episode_index:02d}_{title}"
    ep_dir = os.path.join(series_dir, ep_dir_name)

    if os.path.exists(ep_dir):
        print(f"⚠️ 分集已存在: {ep_dir_name}")
        resp = input("覆盖文件？(y/N): ").strip().lower()
        if resp != 'y':
            return None
    else:
        os.makedirs(ep_dir)

    date_str = datetime.now().strftime("%Y-%m-%d")
    created = 0
    for filename, template in EPISODE_FILES.items():
        filepath = os.path.join(ep_dir, filename)
        if os.path.exists(filepath):
            print(f"  ⏭ 跳过: {filename}")
            continue

        content = template.format(ep_title=title, series_name=series_name, date=date_str)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        created += 1
        print(f"  ✅ {filename}")

    print(f"\n📁 {ep_dir}")
    print(f"📄 {created}/10 个文件已创建")
    return ep_dir


def main():
    parser = argparse.ArgumentParser(description='单集快速创建器 - 未央映像局')
    parser.add_argument('--series', '-s', required=True, help='系列标识（如001_山海经）')
    parser.add_argument('--episode', '-e', type=int, required=True, help='分集编号')
    parser.add_argument('--title', '-t', required=True, help='分集标题（如：烛龙睁眼）')

    args = parser.parse_args()

    print(f"🎬 未央映像局 — 单集创建器")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    create_episode(args.series, args.episode, args.title)


if __name__ == "__main__":
    main()
