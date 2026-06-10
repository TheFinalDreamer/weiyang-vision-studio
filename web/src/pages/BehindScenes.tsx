export default function BehindScenes() {
  const workflow = [
    { step: '01', title: '脚本与世界观构建', desc: '基于古籍原文、原创故事或客户需求，编写精炼的短片脚本。确定每集的核心钩子、叙事节奏与视觉意象。', tools: ['ChatGPT', 'Claude', 'Obsidian'] },
    { step: '02', title: '分镜与视觉概念设计', desc: '将文字转化为分镜脚本，确定镜头运动、构图与色彩调性。同步进行视觉概念稿的AI生成实验。', tools: ['Midjourney', 'DALL-E', 'Stable Diffusion'] },
    { step: '03', title: 'AI图像生成与精修', desc: '使用多个AI图像生成工具生成关键帧。反复迭代prompt，筛选最优图像，并进行后期合成与精修。', tools: ['Midjourney', 'SD + ControlNet', 'Photoshop AI'] },
    { step: '04', title: 'AI视频生成', desc: '将关键帧导入AI视频生成工具，生成动态片段。控制运动幅度、镜头推拉与转场效果。', tools: ['Runway', 'Pika', 'Kling', 'Sora'] },
    { step: '05', title: '配音与音效设计', desc: 'AI配音生成旁白与对话，配以氛围音效与配乐。东方史诗用编钟与鼓，科幻用合成器与低音。', tools: ['ElevenLabs', 'Suno', 'Udio'] },
    { step: '06', title: '剪辑、调色与成片', desc: '将所有素材整合剪辑，统一调色，添加片头片尾与字幕。输出适配抖音竖屏的核心版本，同时保留横屏导演版。', tools: ['DaVinci Resolve', 'Premiere Pro', 'CapCut'] },
  ]

  const toolsUsed = [
    { category: '图像生成', items: 'Midjourney / Stable Diffusion / DALL-E' },
    { category: '视频生成', items: 'Runway Gen-4 / Pika / Kling / Sora' },
    { category: '音频生成', items: 'ElevenLabs / Suno / Udio' },
    { category: '后期制作', items: 'DaVinci Resolve / Premiere Pro / CapCut' },
    { category: '文案策划', items: 'ChatGPT / Claude / Notion' },
  ]

  return (
    <div className="page-section">
      <h1>幕后生成</h1>
      <p className="subtitle">BEHIND THE SCENES</p>

      {/* Workflow */}
      <h2 style={{ color: 'var(--color-gold)', fontSize: '1.1rem', marginBottom: '1.5rem', letterSpacing: '0.08em' }}>制作流程</h2>
      <div className="grid-2" style={{ marginBottom: '3rem' }}>
        {workflow.map((ws) => (
          <div key={ws.step} className="card">
            <div style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start' }}>
              <div style={{ fontSize: '2rem', fontWeight: 700, color: 'var(--color-gold)', fontFamily: 'var(--font-display)', lineHeight: 1, flexShrink: 0 }}>
                {ws.step}
              </div>
              <div>
                <h3 style={{ fontSize: '1.1rem', marginBottom: '0.5rem' }}>{ws.title}</h3>
                <p>{ws.desc}</p>
                <div style={{ marginTop: '0.75rem' }}>
                  <span className="tag">工具：{ws.tools.join(' / ')}</span>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Tools */}
      <h2 style={{ color: 'var(--color-gold)', fontSize: '1.1rem', marginBottom: '1.5rem', letterSpacing: '0.08em' }}>工具清单</h2>
      <div className="grid-3" style={{ marginBottom: '3rem' }}>
        {toolsUsed.map((t) => (
          <div key={t.category} className="card" style={{ padding: '1.5rem' }}>
            <h3 style={{ fontSize: '0.95rem', marginBottom: '0.5rem' }}>{t.category}</h3>
            <p style={{ fontSize: '0.85rem' }}>{t.items}</p>
          </div>
        ))}
      </div>

      {/* Philosophy */}
      <div style={{
        background: 'var(--color-dark)',
        border: '1px solid rgba(200,155,60,0.15)',
        borderRadius: '4px',
        padding: '3rem 2rem',
        marginBottom: '2rem',
      }}>
        <h2 style={{ color: 'var(--color-gold-light)', fontFamily: 'var(--font-display)', fontSize: '1.5rem', marginBottom: '1.5rem', letterSpacing: '0.06em', textAlign: 'center' }}>
          创作哲学
        </h2>
        <div style={{ maxWidth: '700px', margin: '0 auto' }}>
          <p style={{ color: 'var(--color-muted)', lineHeight: 2, marginBottom: '1.5rem' }}>
            AI是工具，不是创作者。未央映像局的每一部短片背后，都有人的审美判断、叙事意图与文化理解在主导。
          </p>
          <p style={{ color: 'var(--color-muted)', lineHeight: 2, marginBottom: '1.5rem' }}>
            AI让我们能够以极低的成本实现神话与幻想世界的视觉化——这些故事在过去需要千万预算才可能被制作出来。我们的使命不是"替代传统影视"，而是为那些永远不会被好莱坞制片厂考虑的故事，创造一个存在的空间。
          </p>
          <p style={{ color: 'var(--color-muted)', lineHeight: 2 }}>
            每一集短片的prompt背后，是数十小时的古籍研究、视觉参考收集、风格实验与反复迭代。AI不是魔法——它是新一代创作者的画笔。而真正赋予作品灵魂的，永远是人。
          </p>
        </div>
      </div>
    </div>
  )
}
