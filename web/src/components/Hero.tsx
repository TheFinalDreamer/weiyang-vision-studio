interface HeroProps {
  title?: string
  subtitle?: string
}

export default function Hero({ title, subtitle }: HeroProps) {
  return (
    <section className="hero">
      <div className="hero-bg" />
      <div className="hero-content">
        <h1 className="hero-title">
          {title || '用AI拍一些现实里拍不出来的故事'}
        </h1>
        <p className="hero-subtitle">
          {subtitle || '神话、怪谈、科幻、废土与不存在的电影，都在这里放映。'}
        </p>
        <div className="hero-actions">
          <a href="/works" className="btn btn-primary">查看作品</a>
          <a href="/series" className="btn btn-outline">进入系列宇宙</a>
        </div>
      </div>
      <div className="hero-scroll-hint">
        <span />
      </div>
    </section>
  )
}
