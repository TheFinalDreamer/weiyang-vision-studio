export interface RoadmapPhase {
  phase: string
  title: string
  description: string
  series: string[]
  status: string
}

export const roadmapPhases: RoadmapPhase[] = [
  {
    phase: 'Phase 1',
    title: '山海经异兽档案',
    description: '冷启动，10集AI国风神话短片',
    series: ['山海经异兽档案'],
    status: 'active',
  },
  {
    phase: 'Phase 2',
    title: '差异化测试',
    description: '日本规则怪谈 + 不存在的电影预告片',
    series: ['日本规则怪谈', '不存在的电影预告片'],
    status: 'planned',
  },
  {
    phase: 'Phase 3',
    title: '系列扩展',
    description: '西游异闻录 + 西方神话重构 + 东方志怪夜谈',
    series: ['西游异闻录', '西方神话重构', '东方志怪夜谈'],
    status: 'planned',
  },
  {
    phase: 'Phase 4',
    title: '宇宙扩张',
    description: '原创暗黑科幻战争宇宙 + 其他',
    series: ['原创暗黑科幻战争宇宙', '未来废土档案', '原创异常档案', '中式规则怪谈'],
    status: 'planned',
  },
];

export default roadmapPhases
