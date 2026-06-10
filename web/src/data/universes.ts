export interface Universe {
  id: string
  name: string
  tagline: string
  description: string
  category: string
  bgColor: string
}

const universes: Universe[] = [
  {
    id: 'shanhai',
    name: '山海宇宙',
    tagline: '远古异兽，重临人间',
    description: '一个以《山海经》为核心蓝本构建的庞大神话影像宇宙。从烛龙到精卫，每一只异兽都有属于它的视觉史诗。',
    category: '神话',
    bgColor: '#0a0605',
  },
  {
    id: 'kaidan',
    name: '规则怪谈宇宙',
    tagline: '当日常被规则撕裂',
    description: '中式民俗禁忌与日式都市传说交织的恐怖影像宇宙。每一条规则都是生死边界，每一次违反都是不可逆的代价。',
    category: '怪谈',
    bgColor: '#05060a',
  },
  {
    id: 'wasteland',
    name: '废土档案宇宙',
    tagline: '文明焚尽之后，我们是谁',
    description: '核战后300年的废土世界，幸存者、变异生物、残存AI与旧世界遗迹共同构成的末世影像宇宙。',
    category: '科幻/废土',
    bgColor: '#0a0905',
  },
  {
    id: 'dark-scifi',
    name: '暗黑星战争宇宙',
    tagline: '银河燃烧的时代',
    description: '银河联邦纪元2477年，人类与异星文明的百年星际战争。黑暗、宏大、残酷的电影级科幻战争影像。',
    category: '科幻',
    bgColor: '#050608',
  },
  {
    id: 'mythology',
    name: '世界神话重构宇宙',
    tagline: '众神从未离开',
    description: '从希腊、北欧到埃及、凯尔特，用AI影像重新想象全球神话体系。每一帧都是神祗降临的证明。',
    category: '神话',
    bgColor: '#060508',
  },
]

export default universes
