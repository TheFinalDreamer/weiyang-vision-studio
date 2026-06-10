export default function Contact() {
  const services = [
    { title: 'AI短片定制', desc: '为品牌、机构或个人定制AI生成的原创短片。从概念设计到成片交付，全流程AI辅助制作。' },
    { title: '品牌概念短片', desc: '将品牌理念转化为视觉叙事。用幻想电影级的视觉语言，为品牌创造独特的"世界观短片"。' },
    { title: 'IP视觉开发', desc: '为创作者、作家或游戏团队提供AI辅助的IP视觉概念开发服务。包括角色设计、场景设定、世界观美术风格探索。' },
    { title: 'AI创作工作流咨询', desc: '分享我们的AI创作流程与工具链。为影视团队、设计工作室或创意个人提供AI引入创意流程的咨询与培训。' },
    { title: '联合创作', desc: '与创作者、编剧、导演合作开发原创项目。我们提供AI制作能力，您提供故事与审美——共同探索AI影视的可能性。' },
    { title: '内容授权与联动', desc: '未央映像局的原创世界观、角色与视觉素材可用于游戏、出版、衍生品等联动授权。欢迎IP合作探讨。' },
  ]

  return (
    <div className="page-section">
      <h1>商业合作</h1>
      <p className="subtitle">COOPERATION</p>

      <p style={{ color: 'var(--color-muted)', textAlign: 'center', maxWidth: '600px', margin: '0 auto 3rem' }}>
        未央映像局以开放的心态迎接各类合作。以下是我们目前主要的合作方向——
      </p>

      {/* Services */}
      <div className="grid-2" style={{ marginBottom: '3rem' }}>
        {services.map((svc) => (
          <div key={svc.title} className="card" style={{ padding: '1.75rem' }}>
            <h3>{svc.title}</h3>
            <p>{svc.desc}</p>
          </div>
        ))}
      </div>

      {/* Contact Info */}
      <div style={{
        background: 'var(--color-dark)',
        border: '1px solid rgba(200,155,60,0.2)',
        borderRadius: '4px',
        padding: '2.5rem',
        maxWidth: '700px',
        margin: '0 auto',
        textAlign: 'center',
      }}>
        <h2 style={{ color: 'var(--color-gold-light)', fontFamily: 'var(--font-display)', fontSize: '1.3rem', marginBottom: '1rem', letterSpacing: '0.06em' }}>
          联系我们
        </h2>
        <p style={{ color: 'var(--color-muted)', marginBottom: '2rem' }}>
          如需合作，请通过抖音私信联系我们。我们会在48小时内回复。
        </p>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))', gap: '1.5rem' }}>
          <div>
            <div style={{ fontSize: '0.8rem', color: 'var(--color-muted)', marginBottom: '0.5rem', letterSpacing: '0.06em' }}>抖音</div>
            <div style={{ fontSize: '1.05rem', color: 'var(--color-gold-light)' }}>@未央映像局</div>
          </div>
          <div>
            <div style={{ fontSize: '0.8rem', color: 'var(--color-muted)', marginBottom: '0.5rem', letterSpacing: '0.06em' }}>邮箱</div>
            <div style={{ fontSize: '1.05rem', color: 'var(--color-gold-light)' }}>weiyangvision@example.com</div>
          </div>
          <div>
            <div style={{ fontSize: '0.8rem', color: 'var(--color-muted)', marginBottom: '0.5rem', letterSpacing: '0.06em' }}>响应时间</div>
            <div style={{ fontSize: '1.05rem', color: 'var(--color-text)' }}>48小时内</div>
          </div>
        </div>
      </div>

      <p style={{ textAlign: 'center', color: 'var(--color-muted)', fontSize: '0.85rem', marginTop: '2rem' }}>
        目前工作室处于内容生产初期阶段，商业合作项目将根据产能排期。感谢您的理解与关注。
      </p>
    </div>
  )
}
