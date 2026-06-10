export interface Series {
  id: string
  title: string
  subtitle: string
  category: string
  universe: string
  status: 'active' | 'planned' | 'development'
  description: string
  visualStyle: string
  themes: string[]
  plannedEpisodes: number
  currentEpisodes: number
  riskLevel: string
  notes: string
}

const seriesList: Series[] = [
  {
    id: 'shanhaijing-yishou',
    title: '山海经异兽档案',
    subtitle: 'Shanhaijing Beast Archive',
    category: '东方神话 / 国风志怪',
    universe: '东方神话宇宙',
    status: 'active',
    description:
      '以《山海经》为蓝本，用AI重现上古异兽的视觉奇观。每集聚焦一只传说中的神兽，展现其觉醒、降临或毁灭的宏大瞬间。',
    visualStyle: '水墨与写实融合，氤氲雾气与金光交织，古老卷轴纹理',
    themes: ['上古神话', '异兽觉醒', '天地异象', '文明敬畏'],
    plannedEpisodes: 10,
    currentEpisodes: 0,
    riskLevel: '中',
    notes: '当前主力系列，已完成概念设计与分镜规划',
  },
  {
    id: 'xiyou-yiwenlu',
    title: '西游异闻录',
    subtitle: 'Tales of the Journey West',
    category: '东方神魔 / 古典重构',
    universe: '东方神话宇宙',
    status: 'planned',
    description:
      '重构《西游记》世界观，以暗黑史诗视角讲述取经路上的隐秘故事。神佛并非全善，妖魔未必全恶。',
    visualStyle: '暗金与赭红，唐卡风格与暗黑幻想融合',
    themes: ['古典重构', '神魔博弈', '信仰与背叛', '暗黑西游'],
    plannedEpisodes: 8,
    currentEpisodes: 0,
    riskLevel: '高',
    notes: '需大量视觉概念设计，暂缓至山海经系列完成后启动',
  },
  {
    id: 'western-myth-rebuild',
    title: '西方神话重构',
    subtitle: 'Western Myth Reconstructed',
    category: '世界神话 / 暗黑史诗',
    universe: '世界神话宇宙',
    status: 'planned',
    description:
      '从希腊、北欧到凯尔特，以暗黑史诗风格重新诠释西方神话中的诸神黄昏、英雄陨落与创世之战。',
    visualStyle: '古典油画质感，厚重的光影对比，暗金与深蓝',
    themes: ['诸神黄昏', '英雄史诗', '命运与抗争', '创世与毁灭'],
    plannedEpisodes: 8,
    currentEpisodes: 0,
    riskLevel: '高',
    notes: '需研究大量西方古典艺术风格参考',
  },
  {
    id: 'japanese-rule-horror',
    title: '日本规则怪谈',
    subtitle: 'Japanese Rule Horror',
    category: '怪谈 / 规则恐怖',
    universe: '怪谈宇宙',
    status: 'planned',
    description:
      '基于日本都市传说与规则怪谈文化，创作一系列围绕"违反规则即死亡"的恐怖短片。',
    visualStyle: '日式恐怖，低饱和度，幽蓝与惨白，胶片颗粒感',
    themes: ['规则恐怖', '都市传说', '不可名状', '日常中的异常'],
    plannedEpisodes: 6,
    currentEpisodes: 0,
    riskLevel: '中',
    notes: '可配合中式规则怪谈形成对比系列',
  },
  {
    id: 'chinese-rule-horror',
    title: '中式规则怪谈',
    subtitle: 'Chinese Rule Horror',
    category: '怪谈 / 中式恐怖',
    universe: '怪谈宇宙',
    status: 'planned',
    description:
      '取材于中国民间禁忌、乡村怪谈与都市传说。红白喜事的规矩、老宅的禁忌、不该进的庙。',
    visualStyle: '红与黑，纸扎美学，民俗元素，阴郁色调',
    themes: ['中式恐怖', '民间禁忌', '纸扎美学', '乡土恐惧'],
    plannedEpisodes: 6,
    currentEpisodes: 0,
    riskLevel: '中',
    notes: '需注意题材尺度把握',
  },
  {
    id: 'future-wasteland',
    title: '未来废土档案',
    subtitle: 'Future Wasteland Archive',
    category: '科幻 / 末日文明',
    universe: '科幻宇宙',
    status: 'planned',
    description: '文明崩塌后的世界。在废墟与黄沙中，幸存者讲述末日前的故事。',
    visualStyle: '废土美学，黄沙与锈铁，褪色的记忆色调',
    themes: ['末日文明', '记忆与遗忘', '废墟美学', '重生'],
    plannedEpisodes: 5,
    currentEpisodes: 0,
    riskLevel: '低',
    notes: '作为科幻宇宙的入门系列，视觉实现相对可控',
  },
  {
    id: 'dark-scifi-war',
    title: '原创暗黑科幻战争宇宙',
    subtitle: 'Dark Sci-Fi War Universe',
    category: '科幻战争 / 黑暗史诗',
    universe: '原创宇宙',
    status: 'planned',
    description: '完全原创的暗黑科幻战争世界观。星际帝国之间的千年战争。',
    visualStyle: '工业科幻与哥特风格的碰撞，钢铁与暗红，星舰与废墟',
    themes: ['星际战争', '人造意识', '帝国兴衰', '战争哲学'],
    plannedEpisodes: 8,
    currentEpisodes: 0,
    riskLevel: '高',
    notes: '原创世界观需大量前期设定工作，长期规划项目',
  },
  {
    id: 'anomaly-archive',
    title: '原创异常档案',
    subtitle: 'The Anomaly Archive',
    category: '规则怪谈 / 异常档案',
    universe: '原创宇宙',
    status: 'planned',
    description: '以"XX单位异常档案"为框架的完全原创怪谈系列。',
    visualStyle: '档案文件美学，红黑配色，监控画面质感',
    themes: ['异常档案', 'SCP式叙事', '未知恐惧', '政府机密'],
    plannedEpisodes: 10,
    currentEpisodes: 0,
    riskLevel: '中',
    notes: '可配合互动游戏中的"多宇宙图鉴解锁"项目',
  },
  {
    id: 'oriental-night-tales',
    title: '东方志怪夜谈',
    subtitle: 'Oriental Night Tales',
    category: '东方志怪 / 民间传说',
    universe: '东方神话宇宙',
    status: 'planned',
    description: '聚焦于小妖怪、小神仙与凡人的日常交集。蒲松龄式的志怪笔记。',
    visualStyle: '古画质感，淡彩水墨，江南水乡与山野的宁静',
    themes: ['志怪笔记', '人妖之间', '日常奇幻', '蒲松龄式'],
    plannedEpisodes: 8,
    currentEpisodes: 0,
    riskLevel: '低',
    notes: '山海经系列的补充与延伸，风格更轻松',
  },
  {
    id: 'nonexistent-trailers',
    title: '不存在的电影预告片',
    subtitle: 'Trailers for Nonexistent Films',
    category: 'AI原创短片 / 概念预告',
    universe: '原创宇宙',
    status: 'planned',
    description: '为不存在的电影制作概念预告片。它们只存在于AI的生成中。',
    visualStyle: '电影预告片美学，快速剪辑节奏，宏大配乐感',
    themes: ['元电影', '概念艺术', '虚构叙事', '预告片艺术'],
    plannedEpisodes: 5,
    currentEpisodes: 0,
    riskLevel: '低',
    notes: '可作为蹭热点的灵活内容，成本可控',
  },
]

export { seriesList }
export default seriesList
