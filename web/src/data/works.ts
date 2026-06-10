export interface Work {
  id: string
  title: string
  series: string
  episode: number
  subject: string
  description: string
  hook: string
  visualStyle: string
  duration: string
  status: 'planned' | 'in_progress' | 'completed'
  douyinUrl: string
  coverImage: string
  tags: string[]
  releaseDate: string
  promptSummary: string
}

export const worksList: Work[] = [
  {
    id: 'ep-01-zhulong',
    title: '烛龙睁眼，白昼降临',
    series: '山海经异兽档案',
    episode: 1,
    subject: '烛龙',
    description:
      '西北海之外，赤水之北，有章尾山。有神，人面蛇身而赤，直目正乘，其瞑乃晦，其视乃明。',
    hook: '烛龙睁眼，黑夜变白昼。当它闭上双眼，世界将陷入永夜。',
    visualStyle: '赤红鳞片在暗夜中发出微光，睁开双眼的瞬间金光炸裂，照亮整个山脉',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['烛龙', '上古神兽', '钟山之神', '昼夜交替'],
    releaseDate: '',
    promptSummary: '烛龙觉醒，金光撕裂黑暗，昼夜法则被打破',
  },
  {
    id: 'ep-02-nine-tailed-fox',
    title: '九尾狐走出青丘',
    series: '山海经异兽档案',
    episode: 2,
    subject: '九尾狐',
    description:
      '青丘之山，有兽焉，其状如狐而九尾，其音如婴儿，能食人，食者不蛊。',
    hook: '九条尾巴拂过月色，青丘之门缓缓开启。她走出来，人间从此多了一种叫"狐"的美。',
    visualStyle: '青白交织的雾气中，九尾狐缓步而出，月光穿过她的尾巴洒下银辉',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['九尾狐', '青丘', '上古妖兽', '月下狐影'],
    releaseDate: '',
    promptSummary: '月下青丘，九尾狐破开结界，踏入人间',
  },
  {
    id: 'ep-03-kunpeng',
    title: '鲲鹏从北冥升起',
    series: '山海经异兽档案',
    episode: 3,
    subject: '鲲鹏',
    description:
      '北冥有鱼，其名为鲲。鲲之大，不知其几千里也。化而为鸟，其名为鹏。',
    hook: '北冥深处，一个巨大的黑影开始上升。当它跃出水面时，整个海洋都在颤抖。',
    visualStyle: '深海暗蓝渐变到天际金色，鲲化鹏的瞬间鳞片化作羽翼，遮天蔽日',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['鲲鹏', '北冥', '化形', '天地巨兽'],
    releaseDate: '',
    promptSummary: '鲲鹏从北冥破海而出，鱼化鸟，翅展遮天',
  },
  {
    id: 'ep-04-xiangliu',
    title: '相柳现世，九首吞河',
    series: '山海经异兽档案',
    episode: 4,
    subject: '相柳',
    description:
      '共工之臣曰相柳氏，九首人面蛇身，自环山以下。其所歍所尼，即为源泽。',
    hook: '九颗头颅从深泽中升起，每一张嘴都在吞噬河流。大地上毒泽蔓延，万物枯萎。',
    visualStyle: '墨绿水泽与毒雾，九首扭曲的动态构图，蛇身的鳞片反射冷光',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['相柳', '九首蛇', '毒泽', '上古凶兽'],
    releaseDate: '',
    promptSummary: '相柳九首破泽而出，剧毒蔓延，河流断流',
  },
  {
    id: 'ep-05-taotie',
    title: '饕餮苏醒，吞下古城',
    series: '山海经异兽档案',
    episode: 5,
    subject: '饕餮',
    description:
      '有兽焉，其状如羊身人面，其目在腋下，虎齿人爪，其音如婴儿，名曰狍鸮，是食人。',
    hook: '古城地下传来咀嚼声。当饕餮张开嘴的时候，整座城开始往它的喉咙里坠落。',
    visualStyle: '青铜器纹饰风格，暗绿铜锈与暗红火光，饕餮的巨口如同深渊',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['饕餮', '青铜器', '古城吞噬', '上古凶兽'],
    releaseDate: '',
    promptSummary: '饕餮于古城之下苏醒，巨口吞噬整座城池',
  },
  {
    id: 'ep-06-qiongqi',
    title: '穷奇降临，风暴倒悬',
    series: '山海经异兽档案',
    episode: 6,
    subject: '穷奇',
    description:
      '有兽焉，其状如虎有翼，音如嗥狗，名曰穷奇，是食人从头始。',
    hook: '天空突然暗下来。那不是乌云——是一双遮住太阳的翅膀。穷奇从风暴之眼中降临。',
    visualStyle: '暴风雷电的暗紫色调，虎身双翼的凌厉剪影，闪电照亮利齿',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['穷奇', '有翼虎', '风暴降世', '上古凶兽'],
    releaseDate: '',
    promptSummary: '穷奇从风暴之眼降临，双翼蔽日，雷电缠身',
  },
  {
    id: 'ep-07-baize',
    title: '白泽开口，预言人间大劫',
    series: '山海经异兽档案',
    episode: 7,
    subject: '白泽',
    description:
      '白泽，能言语，通达万物之情，知鬼神之事。黄帝巡狩，至东海，于海滨得白泽神兽。',
    hook: '当白泽开口说话，万物静默。它说的每一句话，都将成为未来三年的预言。',
    visualStyle: '圣洁白光与祥云，白泽站在山巅，金色的符文围绕它旋转',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['白泽', '通言神兽', '预言', '上古瑞兽'],
    releaseDate: '',
    promptSummary: '白泽立于山巅，开口说出人间大劫的预言',
  },
  {
    id: 'ep-08-yinglong',
    title: '应龙落海，天雨不止',
    series: '山海经异兽档案',
    episode: 8,
    subject: '应龙',
    description:
      '应龙，龙之有翼者也。处南极，杀蚩尤与夸父，不得复上，故下数旱。',
    hook: '应龙划破天空，坠入东海。从那天起，雨再也没有停过。',
    visualStyle: '青蓝与银灰的雨幕，应龙有翼划过天际的壮丽弧线，海面激起千层浪',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['应龙', '有翼之龙', '落海', '上古战神'],
    releaseDate: '',
    promptSummary: '应龙从天坠落东海，天降大雨，七日不止',
  },
  {
    id: 'ep-09-kuafu',
    title: '夸父逐日，山河干裂',
    series: '山海经异兽档案',
    episode: 9,
    subject: '夸父',
    description:
      '夸父与日逐走。渴，欲得饮，饮于河渭，河渭不足，北饮大泽。道渴而死。弃其杖，化为邓林。',
    hook: '一个巨人追逐太阳。他每踏一步，脚下的河就干涸一条。他倒下的地方，长出了整片森林。',
    visualStyle: '橙金与焦褐的干裂大地，夸父巨大的剪影与太阳的对峙',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['夸父', '逐日', '大荒巨人', '上古悲壮'],
    releaseDate: '',
    promptSummary: '夸父追逐太阳，大地干裂，最终化为邓林',
  },
  {
    id: 'ep-10-jingwei',
    title: '精卫填海，万鸟归潮',
    series: '山海经异兽档案',
    episode: 10,
    subject: '精卫',
    description:
      '炎帝之少女，名曰女娃。女娃游于东海，溺而不返，故为精卫，常衔西山之木石，以堙于东海。',
    hook: '一只鸟衔着石子飞向大海。接着是十只、百只、千只——万鸟齐飞，它们要把大海填平。',
    visualStyle: '海天之间的渐变色，万鸟如潮水般汇聚，精卫化作流光引领鸟群',
    duration: '60s',
    status: 'planned',
    douyinUrl: '',
    coverImage: '',
    tags: ['精卫', '填海', '万鸟归潮', '上古悲壮', '不屈'],
    releaseDate: '',
    promptSummary: '精卫化鸟衔石填海，万鸟追随，化为不灭的意志',
  },
]

export default worksList
