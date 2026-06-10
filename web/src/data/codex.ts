export interface CodexEntry {
  id: string
  name: string
  type: string
  seriesId: string
  description: string
  visualKeywords: string[]
}

export const codexList: CodexEntry[] = [
  {"id": "codex-zhulong", "name": "烛龙", "type": "beast", "seriesId": "shanhaijing", "description": "钟山之神，人面蛇身，睁眼为昼，闭眼为夜", "visualKeywords": ["蛇身", "赤红", "人面", "极光", "昼夜"]},
  {"id": "codex-ninefox", "name": "九尾狐", "type": "beast", "seriesId": "shanhaijing", "description": "青丘之山有兽焉，其状如狐而九尾，其音如婴儿", "visualKeywords": ["九尾", "青丘", "白毛", "妖异", "狐火"]},
  {"id": "codex-kunpeng", "name": "鲲鹏", "type": "beast", "seriesId": "shanhaijing", "description": "北冥有鱼，其名为鲲。化而为鸟，其名为鹏。", "visualKeywords": ["巨鱼", "化鸟", "北冥", "深渊", "遮天"]},
  {"id": "codex-xiangliu", "name": "相柳", "type": "beast", "seriesId": "shanhaijing", "description": "九首蛇身，自环九丘，其所歍所尼，即为源泽，不辛乃苦，百兽莫能处", "visualKeywords": ["九首", "蛇身", "毒泽", "沼泽", "腐蚀"]},
  {"id": "codex-taotie", "name": "饕餮", "type": "beast", "seriesId": "shanhaijing", "description": "其状如羊身人面，其目在腋下，虎齿人爪，其音如婴儿，是食人", "visualKeywords": ["贪噬", "巨口", "羊身", "人面", "吞噬"]},
  {"id": "codex-qiongqi", "name": "穷奇", "type": "beast", "seriesId": "shanhaijing", "description": "其状如虎，有翼，食人从首之始", "visualKeywords": ["虎身", "双翼", "风暴", "倒悬", "异兽"]},
  {"id": "codex-baize", "name": "白泽", "type": "god", "seriesId": "shanhaijing", "description": "白泽能言语，通万物之情，知鬼神之事", "visualKeywords": ["白色", "独角", "智慧", "预言", "祥瑞"]},
  {"id": "codex-yinglong", "name": "应龙", "type": "god", "seriesId": "shanhaijing", "description": "有翼的龙，处南极，杀蚩尤与夸父，不得复上", "visualKeywords": ["翼龙", "天雨", "坠落", "双翼", "龙鳞"]},
  {"id": "codex-kuafu", "name": "夸父", "type": "god", "seriesId": "shanhaijing", "description": "夸父与日逐走，入日。渴欲得饮，饮于河渭，河渭不足", "visualKeywords": ["巨人", "逐日", "干裂", "山河", "奔跑"]},
  {"id": "codex-jingwei", "name": "精卫", "type": "god", "seriesId": "shanhaijing", "description": "炎帝之少女名曰女娃，溺而不返，故为精卫，常衔西山之木石以堙于东海", "visualKeywords": ["小鸟", "衔石", "东海", "潮汐", "万鸟"]},
]

export default codexList
