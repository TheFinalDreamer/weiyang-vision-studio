import seriesList from '../data/series'

const statusLabels: Record<string, { label: string; color: string }> = {
  active: { label: '制作中', color: '#C89B3C' },
  planned: { label: '规划中', color: '#9A9486' },
  development: { label: '开发中', color: '#6F1D1B' },
}

export default function Series() {
  const active = seriesList.filter((s) => s.status === 'active')
  const planned = seriesList.filter((s) => s.status !== 'active')

  return (
    <div className="page-section">
      <h1>系列宇宙</h1>
      <p className="subtitle">SERIES UNIVERSES</p>

      {active.length > 0 && (
        <>
          <h2 style={{ color: 'var(--color-gold)', fontSize: '1.1rem', marginBottom: '1.5rem', letterSpacing: '0.08em' }}>
            制作中
          </h2>
          <div className="grid-2" style={{ marginBottom: '3rem' }}>
            {active.map((s) => {
              const st = statusLabels[s.status] || statusLabels.planned
              return (
                <div key={s.id} className="series-card">
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.75rem' }}>
                    <h3 style={{ margin: 0 }}>{s.title}</h3>
                    <span style={{ color: st.color, fontSize: '0.75rem', border: `1px solid ${st.color}`, padding: '0.15rem 0.6rem', borderRadius: '2px', letterSpacing: '0.06em', whiteSpace: 'nowrap' }}>
                      {st.label}
                    </span>
                  </div>
                  <p style={{ color: 'var(--color-muted)', fontSize: '0.85rem', marginBottom: '0.5rem' }}>{s.subtitle}</p>
                  <p>{s.description}</p>
                  <div style={{ marginTop: '1rem', display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                    <span className="tag">{s.category}</span>
                    <span className="tag">{s.universe}</span>
                  </div>
                  {s.themes.length > 0 && (
                    <div style={{ marginTop: '0.75rem', display: 'flex', gap: '0.4rem', flexWrap: 'wrap' }}>
                      {s.themes.map((t: string) => (
                        <span key={t} style={{ color: 'var(--color-muted)', fontSize: '0.75rem', border: '1px solid rgba(154,148,134,0.3)', padding: '0.1rem 0.5rem', borderRadius: '2px' }}>{t}</span>
                      ))}
                    </div>
                  )}
                  <div className="count">{s.currentEpisodes}/{s.plannedEpisodes} 集 &middot; 风险：{s.riskLevel}</div>
                </div>
              )
            })}
          </div>
        </>
      )}

      <h2 style={{ color: 'var(--color-gold)', fontSize: '1.1rem', marginBottom: '1.5rem', letterSpacing: '0.08em' }}>
        规划中
      </h2>
      <div className="grid-2">
        {planned.map((s) => {
          const st = statusLabels[s.status] || statusLabels.planned
          return (
            <div key={s.id} className="series-card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.75rem' }}>
                <h3 style={{ margin: 0 }}>{s.title}</h3>
                <span style={{ color: st.color, fontSize: '0.75rem', border: `1px solid ${st.color}`, padding: '0.15rem 0.6rem', borderRadius: '2px', letterSpacing: '0.06em', whiteSpace: 'nowrap' }}>
                  {st.label}
                </span>
              </div>
              <p style={{ color: 'var(--color-muted)', fontSize: '0.85rem', marginBottom: '0.5rem' }}>{s.subtitle}</p>
              <p>{s.description}</p>
              <div style={{ marginTop: '1rem', display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                <span className="tag">{s.category}</span>
                <span className="tag">{s.universe}</span>
              </div>
              {s.themes.length > 0 && (
                <div style={{ marginTop: '0.75rem', display: 'flex', gap: '0.4rem', flexWrap: 'wrap' }}>
                  {s.themes.map((t: string) => (
                    <span key={t} style={{ color: 'var(--color-muted)', fontSize: '0.75rem', border: '1px solid rgba(154,148,134,0.3)', padding: '0.1rem 0.5rem', borderRadius: '2px' }}>{t}</span>
                  ))}
                </div>
              )}
              <div className="count">{s.currentEpisodes}/{s.plannedEpisodes} 集 &middot; 风险：{s.riskLevel}</div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
