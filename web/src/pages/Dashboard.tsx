import seriesList from '../data/series'
import works from '../data/works'
import codex from '../data/codex'
import { roadmapPhases } from '../data/roadmap'

export default function Dashboard() {
  const activeCount = seriesList.filter((s) => s.status === 'active').length
  const plannedCount = seriesList.filter((s) => s.status === 'planned').length
  const devCount = seriesList.filter((s) => s.status === 'development').length
  const totalWorks = works.length
  const codexEntries = codex.length

  const stats = [
    { label: '活跃系列', value: activeCount, unit: '个', color: '#C89B3C' },
    { label: '规划系列', value: plannedCount, unit: '个', color: '#9A9486' },
    { label: '计划作品', value: totalWorks, unit: '集', color: '#F2D27A' },
    { label: '图鉴条目', value: codexEntries, unit: '条', color: '#6F1D1B' },
  ]

  return (
    <div className="page-section">
      <h1>数据中心</h1>
      <p className="subtitle">DASHBOARD</p>

      <div style={{
        background: 'var(--color-dark)',
        border: '1px solid rgba(200,155,60,0.15)',
        borderRadius: '4px',
        padding: '1.5rem 2rem',
        marginBottom: '2.5rem',
        textAlign: 'center',
        color: 'var(--color-muted)',
        fontSize: '0.9rem',
      }}>
        数据功能开发中。以下为当前内容生产的概览数据。
      </div>

      {/* Stats */}
      <div className="grid-3" style={{ marginBottom: '3rem' }}>
        {stats.map((stat) => (
          <div key={stat.label} className="card" style={{ textAlign: 'center', padding: '2rem' }}>
            <div style={{ fontSize: '2.5rem', fontWeight: 700, color: stat.color, fontFamily: 'var(--font-display)', marginBottom: '0.5rem' }}>
              {stat.value}<span style={{ fontSize: '1rem', fontWeight: 400, color: 'var(--color-muted)' }}>{stat.unit}</span>
            </div>
            <div style={{ color: 'var(--color-muted)', fontSize: '0.85rem', letterSpacing: '0.06em' }}>{stat.label}</div>
          </div>
        ))}
      </div>

      {/* Series Progress */}
      <h2 style={{ color: 'var(--color-gold)', fontSize: '1.1rem', marginBottom: '1.5rem', letterSpacing: '0.08em' }}>
        系列进度概览
      </h2>
      <div className="grid-2" style={{ marginBottom: '3rem' }}>
        {seriesList.map((s) => {
          const pct = s.plannedEpisodes > 0 ? Math.round((s.currentEpisodes / s.plannedEpisodes) * 100) : 0
          const statusColors: Record<string, string> = { active: '#C89B3C', planned: '#9A9486', development: '#6F1D1B' }
          const statusLabels: Record<string, string> = { active: '制作中', planned: '规划中', development: '开发中' }
          return (
            <div key={s.id} className="card" style={{ padding: '1.5rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <h3 style={{ fontSize: '1rem', margin: 0 }}>{s.title}</h3>
                <span style={{ color: statusColors[s.status] || 'var(--color-muted)', fontSize: '0.75rem', border: `1px solid ${statusColors[s.status] || '#9A9486'}`, padding: '0.15rem 0.6rem', borderRadius: '2px' }}>
                  {statusLabels[s.status] || s.status}
                </span>
              </div>
              <div style={{ marginBottom: '0.75rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', color: 'var(--color-muted)', marginBottom: '0.35rem' }}>
                  <span>完成进度</span>
                  <span>{s.currentEpisodes} / {s.plannedEpisodes} 集 ({pct}%)</span>
                </div>
                <div style={{ width: '100%', height: '4px', background: 'rgba(154,148,134,0.2)', borderRadius: '2px', overflow: 'hidden' }}>
                  <div style={{ width: `${pct}%`, height: '100%', background: s.status === 'active' ? 'var(--color-gold)' : 'var(--color-muted)', borderRadius: '2px' }} />
                </div>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', color: 'var(--color-muted)' }}>
                <span>风险：{s.riskLevel}</span>
                <span>{s.category}</span>
              </div>
            </div>
          )
        })}
      </div>

      {/* Roadmap */}
      <h2 style={{ color: 'var(--color-gold)', fontSize: '1.1rem', marginBottom: '1.5rem', letterSpacing: '0.08em' }}>
        路线图
      </h2>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem', marginBottom: '2rem' }}>
        {roadmapPhases.map((phase) => (
          <div key={phase.phase} className="card" style={{ padding: '1.5rem', display: 'flex', gap: '1.5rem', alignItems: 'flex-start' }}>
            <div style={{
              flexShrink: 0,
              width: '48px',
              height: '48px',
              borderRadius: '50%',
              border: `2px solid ${phase.status === 'active' ? 'var(--color-gold)' : 'var(--color-muted)'}`,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '0.85rem',
              fontWeight: 700,
              color: phase.status === 'active' ? 'var(--color-gold-light)' : 'var(--color-muted)',
            }}>
              {phase.phase.slice(-1)}
            </div>
            <div style={{ flex: 1 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.5rem' }}>
                <h3 style={{ fontSize: '1rem', margin: 0 }}>{phase.title}</h3>
                <span style={{
                  color: phase.status === 'active' ? 'var(--color-gold)' : 'var(--color-muted)',
                  fontSize: '0.75rem',
                  border: `1px solid ${phase.status === 'active' ? 'var(--color-gold)' : 'rgba(154,148,134,0.4)'}`,
                  padding: '0.15rem 0.6rem',
                  borderRadius: '2px',
                }}>
                  {phase.status === 'active' ? '进行中' : '规划中'}
                </span>
              </div>
              <p style={{ fontSize: '0.9rem', marginBottom: '0.5rem' }}>{phase.description}</p>
              <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap' }}>
                {phase.series.map((s: string) => (
                  <span key={s} className="tag">{s}</span>
                ))}
              </div>
            </div>
          </div>
        ))}
      </div>

      <div style={{
        background: 'var(--color-dark)',
        border: '1px solid rgba(200,155,60,0.15)',
        borderRadius: '4px',
        padding: '1.5rem 2rem',
        textAlign: 'center',
        color: 'var(--color-muted)',
        fontSize: '0.9rem',
      }}>
        更详细的运营数据、观众分析、AI使用统计等功能正在开发中。Dashboard将逐步升级为内容生产的驾驶舱。
      </div>
    </div>
  )
}
