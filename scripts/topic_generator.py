#!/usr/bin/env python3
"""
选题批量生成器
用途：根据赛道和栏目批量生成选题表CSV文件
运行命令：python topic_generator.py
输出：outputs/topics_batch.csv
"""

import csv
import os
import sys
from datetime import datetime

# 修复Windows GBK编码问题
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# ============================================================
# 配置区：修改这里的参数来生成不同栏目的选题
# ============================================================

CONFIG = {
    "account_name": "墨言视界",
    "columns": [
        {
            "name": "山海异兽志",
            "keywords": ["山海经", "神兽", "异兽", "神话", "妖怪", "上古"],
            "count": 15,
            "duration_range": "30-45秒",
            "difficulty": "★★☆",
        },
        {
            "name": "历史名场面",
            "keywords": ["历史", "名场面", "还原", "古代", "战争", "帝王"],
            "count": 15,
            "duration_range": "45-60秒",
            "difficulty": "★★★",
        },
        {
            "name": "国风冷知识",
            "keywords": ["冷知识", "古代", "文化", "有趣", "你不知道"],
            "count": 10,
            "duration_range": "25-35秒",
            "difficulty": "★☆☆",
        },
        {
            "name": "AI工具实验室",
            "keywords": ["AI", "工具", "教程", "技巧", "效率"],
            "count": 5,
            "duration_range": "40-60秒",
            "difficulty": "★★☆",
        },
        {
            "name": "代码诗词",
            "keywords": ["诗词", "还原", "古诗", "画面", "诗人"],
            "count": 5,
            "duration_range": "30-40秒",
            "difficulty": "★★☆",
        },
    ],
}

# ============================================================
# 选题模板库：每个栏目的示例选题模板
# ============================================================

TOPIC_TEMPLATES = {
    "山海异兽志": [
        "AI还原了山海经里的{name}，和你想的完全不一样",
        "山海经里最{adj}的异兽——{name}",
        "{name}到底长什么样？AI参考古画还原",
        "你知道{name}吗？山海经里{desc}的神兽",
        "{name}：从山海经到现代影视，形象变了多少次",
        "山海经异兽图鉴：{name}篇",
        "上古神话里的{name}，真实原型可能是什么",
        "{name}——{dynasty}人眼中的{desc}之兽",
        "用AI打开山海经：{name}的{n}个细节",
        "山海经异兽排行榜：{name}能排第几",
        "为什么古人会想象出{name}这种生物",
        "山海经·{name}：{action}的{adj}神兽",
        "AI眼中的{name}，比文字描述更震撼",
        "{name}全解析：从外形到传说，一次看懂",
        "如果{name}活在现代，大概长这样",
    ],
    "历史名场面": [
        "AI还原{year}年前的{event}",
        "如果当时有手机，{event}拍到的会是",
        "{person}在{place}的最后一刻",
        "{dynasty}最{adj}的{num}分钟",
        "历史书不会给你看：{event}的真实画面",
        "AI还原了{person}眼中的{scene}",
        "{person}——{age}岁的{title}",
        "那一年{event}，改变了一个朝代",
        "中国历史上最{adj}的{num}个瞬间：{event}",
        "{person}和{person2}，{place}的{num}次对决",
        "AI带你穿越回{dynasty}，看{event}",
        "如果历史是电影：{event}高潮片段",
        "{person}一生最重要的{num}个决定",
        "{dynasty}末年：{event}的真相",
        "教科书上{num}句话的事，AI还原了{num2}分钟",
    ],
    "国风冷知识": [
        "99%的人不知道：{fact}",
        "你从小被误导的{num}个传统文化：{fact}",
        "古代人{action}的真相：{fact}",
        "这个成语最初的意思其实是：{fact}",
        "为什么{question}？答案出乎意料",
        "{dynasty}人的{thing}，和现在完全不一样",
        "中国最{adj}的{thing}，藏在{place}",
        "一个冷知识：{fact}",
        "古人{action}吗？{answer}",
        "汉字里的秘密：{word}为什么这样写",
    ],
    "AI工具实验室": [
        "用{ tool }做了{num}条视频，效果{adj}",
        "{tool1} vs {tool2}，谁才是{type}最强",
        "教你用{tool}做{content}，只要{time}分钟",
        "这个{price}的AI工具，{feature}太强了",
        "AI视频{num}个技巧：让你的画质从糊变清晰",
        "零成本做{content}的完整工具链",
        "为什么你的AI视频总是{problem}？{num}个参数解决",
        "{tool}这个隐藏功能，90%的人不知道",
        "AI视频从0到1，新手最常犯的{num}个错误",
        "实测{tool}生成{content}，结果{adj}",
    ],
    "代码诗词": [
        "\"{verse}\"——AI还原了{poet}看到的{scene}",
        "如果把\"{verse}\"写成代码：{poet}的{poem}",
        "{poet}没骗我们：AI还原\"{verse}\"",
        "\"{verse}\"到底是怎样的画面？AI告诉你",
        "{dynasty}最美的一句诗：AI还原\"{verse}\"",
        "用算法解析{poet}的{poem}，发现了{num}个秘密",
        "当AI读了{num}遍{poem}......",
        "\"{verse}\"——{poet}在{place}写下的{num}个字",
        "这句诗我背了{num}年，AI让我第一次看懂了",
        "{poet}在{poem}里藏了一个画面，AI找到了",
    ],
}

# 每类模板的填充词库
FILLER_WORDS = {
    "山海异兽志": {
        "name": ["九尾狐", "饕餮", "凤凰", "应龙", "穷奇", "毕方", "烛龙", "白泽", "麒麟", "鲲鹏",
                  "梼杌", "混沌", "青龙", "玄武", "白虎", "朱雀", "獬豸", "貔貅", "螭吻", "刑天"],
        "adj": ["可怕", "神秘", "美丽", "诡异", "强大", "稀有", "震撼", "传奇", "恐怖", "神圣"],
        "desc": ["掌管风雨", "通晓万物", "吞噬天地", "守护一方", "带来祥瑞", "预示灾难", "变化万千", "力大无穷"],
        "dynasty": ["商周", "秦汉", "唐宋", "明清", "上古"],
        "n": ["3", "5", "7", "10", "12"],
        "action": ["守护", "毁灭", "创造", "变化", "吞噬"],
    },
    "历史名场面": {
        "event": ["秦始皇登基", "霍去病封狼居胥", "诸葛亮北伐", "关羽水淹七军", "武则天登基",
                  "岳飞北伐", "成吉思汗西征", "郑和下西洋", "李白醉写", "屈原投江"],
        "year": ["2000", "1800", "1500", "800", "500", "2200", "1300"],
        "person": ["秦始皇", "霍去病", "诸葛亮", "关羽", "武则天", "岳飞", "李白", "屈原", "郑和", "曹操"],
        "person2": ["刘邦", "卫青", "司马懿", "张飞", "李世民", "辛弃疾", "杜甫", "苏轼"],
        "place": ["咸阳宫", "狼居胥山", "五丈原", "襄樊", "大明宫", "临安", "漠北", "汨罗江"],
        "scene": ["登基大典", "封禅仪式", "最后一战", "告别时刻", "决胜瞬间"],
        "dynasty": ["秦", "汉", "唐", "宋", "元", "明"],
        "age": ["19", "27", "39", "45", "58", "33"],
        "title": ["少年将军", "千古一帝", "一代诗仙", "武圣", "女皇"],
        "adj": ["震撼", "热血", "悲壮", "传奇", "不可思议", "令人唏嘘"],
        "num": ["10", "5", "3", "7", "1"],
    },
    "国风冷知识": {
        "fact": ["龙其实有九个儿子", "古代也有快递", "衣冠禽兽最初是夸人", "马桶的由来", "古人怎么刷牙",
                  "红色为什么喜庆", "买东西不是买南北", "中国最早的火锅", "古代的冰箱", "八仙原本只有七个人"],
        "question": ["故宫屋顶没有鸟屎", "汉字能流传几千年", "皇帝自称朕", "龙和西方龙不一样"],
        "action": ["上厕所", "看时间", "寄快递", "冰镇饮料", "刷牙"],
        "thing": ["火锅", "快递", "冰箱", "马桶", "官服"],
        "word": ["红", "龙", "朕", "衣冠禽兽", "闭门羹"],
        "answer": ["当然可以", "比你想的先进多了", "早就有了", "和现在差不多"],
        "adj": ["古老", "聪明", "神奇", "离谱", "合理"],
        "place": ["故宫", "长城", "敦煌", "三星堆", "兵马俑"],
    },
    "AI工具实验室": {
        "tool": ["通义万相", "即梦AI", "可灵AI", "剪映AI", "DeepSeek"],
        "tool1": ["可灵AI", "即梦AI", "通义万相"],
        "tool2": ["即梦AI", "Runway", "Pika"],
        "type": ["国风视频", "电影感", "性价比", "AI视频"],
        "content": ["国风短片", "历史还原视频", "科普动画", "AI电影"],
        "time": ["5", "3", "10", "15"],
        "num": ["3", "5", "10", "30"],
        "price": ["免费", "2毛钱", "不要钱"],
        "feature": ["运镜功能", "首尾帧控制", "人物一致性", "免费额度"],
        "problem": ["模糊", "晃动", "人物变形", "色彩不对"],
        "adj": ["惊人", "出乎意料", "让人惊喜", "一言难尽"],
    },
    "代码诗词": {
        "verse": ["大漠孤烟直，长河落日圆", "飞流直下三千尺", "明月几时有", "白日依山尽",
                  "千山鸟飞绝", "会当凌绝顶", "床前明月光", "落霞与孤鹜齐飞"],
        "poet": ["王维", "李白", "苏轼", "杜甫", "柳宗元", "王勃", "张若虚"],
        "poem": ["使至塞上", "望庐山瀑布", "水调歌头", "登鹳雀楼", "江雪", "滕王阁序"],
        "scene": ["边塞", "庐山", "赤壁", "泰山", "江南", "洞庭湖"],
        "dynasty": ["唐", "宋", "元"],
        "place": ["凉州", "庐山", "黄州", "泰山", "岳阳楼"],
        "num": ["5", "7", "10", "20"],
    },
}


def generate_topics(config):
    """根据配置批量生成选题"""
    all_topics = []

    for col in config["columns"]:
        templates = TOPIC_TEMPLATES.get(col["name"], ["{}"])
        fillers = FILLER_WORDS.get(col["name"], {})

        for i in range(col["count"]):
            template = templates[i % len(templates)]

            # 简单替换模板中的占位符
            import random

            result = template
            for key, values in fillers.items():
                placeholder = "{" + key + "}"
                if placeholder in result:
                    result = result.replace(placeholder, random.choice(values), 1)

            # 清理未被替换的占位符
            while "{" in result and "}" in result:
                start = result.find("{")
                end = result.find("}") + 1
                result = result[:start] + "___" + result[end:]

            all_topics.append({
                "序号": len(all_topics) + 1,
                "栏目": col["name"],
                "标题": result,
                "建议时长": col["duration_range"],
                "难度": col["difficulty"],
                "状态": "待制作",
            })

    return all_topics


def save_csv(topics, output_dir="outputs"):
    """保存选题到CSV文件"""
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/选题批量生成_{timestamp}.csv"

    fieldnames = ["序号", "栏目", "标题", "建议时长", "难度", "状态"]
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(topics)

    print(f"✅ 已生成 {len(topics)} 条选题")
    print(f"📁 保存到: {filename}")

    # 统计各栏目数量
    from collections import Counter
    col_count = Counter(t["栏目"] for t in topics)
    print("\n📊 各栏目选题数量：")
    for col_name, count in col_count.items():
        print(f"  {col_name}: {count} 条")

    return filename


def main():
    print(f"🎬 {CONFIG['account_name']} 选题批量生成器")
    print(f"📅 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    topics = generate_topics(CONFIG)
    save_csv(topics)

    print("\n💡 提示：")
    print("  - 修改 CONFIG 字典可以调整各栏目的选题数量")
    print("  - 修改 TOPIC_TEMPLATES 可以自定义选题模板")
    print("  - 修改 FILLER_WORDS 可以扩充词库")


if __name__ == "__main__":
    main()
