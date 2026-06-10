import { useState, useMemo } from 'react'
import worksList from '../data/works'

export default function Works() {
  const [selectedSeries, setSelectedSeries] = useState<string>('全部')

  const seriesNames = useMemo(() => {
    const names = [...new Set(worksList.map((w) => w.series))]
    return names
  }, [])

  const filteredWorks = useMemo(() => {
    if (selectedSeries === '全部') return worksList
    return worksList.filter((w) => w.series === selectedSeries)
  }, [selectedSeries])

  return (
    <div className="page-section">
      <h1>作品档案</h1>
      <p className="subtitle">WORKS ARCHIVE</p>

      {/* Filter */}
      <div style={{ marginBottom: '2rem', display: 'flex', gap: '0.75rem', flexWrap: 'wrap', alignItems: 'center' }}>
        <span style={{ color: 'var(--color-muted)', fontSize: '0.85rem' }}>系列：</span>
        <button
          onClick={() => setSelectedSeries('全部')}
          className="btn-gold"
          style={{
            padding: '0.35rem 1rem',
            fontSize: '0.8rem',
            background: selectedSeries === '全部' ? 'var(--color-gold)' : 'transparent',
            color: selectedSeries === '全部' ? 'var(--color-deep)' : 'var(--color-gold-light)',
          }}
        >
          全部
        </button>
        {seriesNames.map((name) => (
          <button
            key={name}
            onClick={() => setSelectedSeries(name)}
            className="btn-gold"
            style={{
              padding: '0.35rem 1rem',
              fontSize: '0.8rem',
              background: selectedSeries === name ? 'var(--color-gold)' : 'transparent',
              color: selectedSeries === name ? 'var(--color-deep)' : 'var(--color-gold-light)',
            }}
          >
            {name}
          </button>
        ))}
      </div>

      {/* Works List */}
      {selectedSeries === '全部' || selectedSeries === '山海经异兽档案' ? (
        <div style={{ marginBottom: '3rem' }}>
          <h2 style={{ color: 'var(--color-gold)', fontSize: '1.3rem', marginBottom: '1.5rem', fontFamily: 'var(--font-display)', letterSpacing: '0.06em' }}>
            山海经异兽档案 &mdash; 第一季（全10集）
          </h2>
          {filteredWorks.map((w) => (
            <div key={w.id} className="work-item">
              <div className="ep-num">第{w.episode}集 &middot; {w.duration}</div>
              <h3>{w.title}</h3>
              <p>{w.description}</p>
            </div>
          ))}
        </div>
      ) : null}

      {selectedSeries !== '山海经异兽档案' && selectedSeries !== '全部' ? (
        <div>
          {filteredWorks.map((w) => (
            <div key={w.id} className="work-item">
              <div className="ep-num">第{w.episode}集 &middot; {w.duration}</div>
              <h3>{w.title}</h3>
              <p>{w.description}</p>
            </div>
          ))}
        </div>
      ) : null}

      {filteredWorks.length === 0 && (
        <div style={{ textAlign: 'center', padding: '3rem', color: 'var(--color-muted)' }}>
          <p>该系列作品正在制作中，敬请期待。</p>
        </div>
      )}
    </div>
  )
}
