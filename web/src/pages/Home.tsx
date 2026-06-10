import { Link } from 'react-router-dom'
import seriesList from '../data/series'
import works from '../data/works'

export default function Home() {
  const featuredWorks = works.slice(0, 6)
  const previewSeries = seriesList.slice(0, 6)

  return (
    <div>
      {/* Hero */}
      <section className="hero-home">
        <h1>用AI拍一些现实里拍不出来的故事</h1>
        <p className="hero-subtitle">
          神话、怪谈、科幻、废土与不存在的电影，都在这里放映。
        </p>
        <div className="hero-cta">
          <Link to="/works" className="btn-gold">观看作品</Link>
          <Link to="/series" className="btn-gold">探索系列</Link>
        </div>
      </section>

      {/* Featured Works */}
      <section className="page-section">
        <h1>精选作品</h1>
        <p className="subtitle">FEATURED WORKS — 山海经异兽档案 第一季</p>
        <div className="grid-2">
          {featuredWorks.map((w) => (
            <div key={w.id} className="card">
              <span className="tag">第{w.episode}集</span>
              <h3>{w.title}</h3>
              <p>{w.description}</p>
              <div style={{ marginTop: '0.75rem', color: 'var(--color-muted)', fontSize: '0.8rem' }}>
                {w.duration} &middot; {w.series}
              </div>
            </div>
          ))}
        </div>
        <div style={{ marginTop: '2rem' }}>
          <Link to="/works" className="btn-gold">查看全部作品 &rarr;</Link>
        </div>
      </section>

      {/* Series Preview */}
      <section className="page-section" style={{ paddingTop: 0 }}>
        <h1>系列宇宙</h1>
        <p className="subtitle">SERIES UNIVERSES</p>
        <div className="grid-3">
          {previewSeries.map((s) => (
            <Link to="/series" key={s.id} className="series-card">
              <h3>{s.title}</h3>
              <p>{s.description.slice(0, 80)}...</p>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '1rem' }}>
                <span className="tag">{s.category}</span>
                <span className="count">{s.plannedEpisodes} 集</span>
              </div>
            </Link>
          ))}
        </div>
        <div style={{ marginTop: '2rem' }}>
          <Link to="/series" className="btn-gold">探索全部系列 &rarr;</Link>
        </div>
      </section>

      {/* Brand Statement */}
      <section className="page-section" style={{ textAlign: 'center', paddingTop: 0 }}>
        <div style={{
          maxWidth: '800px',
          margin: '0 auto',
          padding: '4rem 2rem',
          borderTop: '1px solid rgba(200, 155, 60, 0.2)',
          borderBottom: '1px solid rgba(200, 155, 60, 0.2)',
        }}>
          <p style={{
            fontFamily: 'var(--font-display)',
            fontSize: 'clamp(1.2rem, 2.5vw, 1.8rem)',
            color: 'var(--color-gold-light)',
            letterSpacing: '0.08em',
            lineHeight: 2,
          }}>
            未央映像局 Weiyang Vision Studio
          </p>
          <p style={{ color: 'var(--color-muted)', marginTop: '1rem', letterSpacing: '0.06em' }}>
            一个AI幻想影像厂牌 — 专注于神话、怪谈、科幻与废土的视觉叙事
          </p>
          <p style={{ color: 'var(--color-muted)', marginTop: '0.5rem', fontSize: '0.9rem' }}>
            抖音搜索 &ldquo;未央映像局&rdquo; 关注我们
          </p>
        </div>
      </section>
    </div>
  )
}
