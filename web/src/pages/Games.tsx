interface GameConcept {
  name: string
  description: string
  status: string
  connection: string
}

const gameConcepts: GameConcept[] = [
  {
    name: '多宇宙图鉴解锁',
    description: '核心互动产品。观众通过观看短片、完成任务解锁各宇宙的异兽/怪物/角色图鉴。每解锁一个条目，可获得AI生成的专属视觉卡片。集齐特定组合可触发隐藏联动内容。',
    status: '开发中',
    connection: '关联所有系列，尤其是山海经异兽档案与异常档案',
  },
  {
    name: '山海经异兽对战',
    description: '基于山海经异兽的轻量策略对战游戏。每只异兽拥有独特技能与属性，玩家组建异兽阵容进行对决。视觉风格为水墨风与国风UI。',
    status: '规划中',
    connection: '基于山海经异兽档案系列',
  },
  {
    name: '规则怪谈：逃出密室',
    description: '文字冒险+选择导向的规则怪谈游戏。玩家在随机生成的怪谈场景中，需要发现并遵守隐藏的"规则"才能存活逃脱。每次违反规则，场景会更加恐怖扭曲。',
    status: '规划中',
    connection: '基于规则怪谈系列（中日双线）',
  },
  {
    name: '未央异闻录：文字冒险',
    description: '互动叙事游戏，玩家扮演"未央映像局"的新人调查员，在多个宇宙中探索异常事件。剧情分支庞大，多结局。每个宇宙有独立的叙事线。',
    status: '规划中',
    connection: '连接所有系列宇宙，为联动大事件做铺垫',
  },
  {
    name: '废土生存日记',
    description: '轻量生存模拟游戏。玩家在末日废土中管理资源、做出道德抉择、记录生存日记。AI动态生成事件与遭遇。',
    status: '规划中',
    connection: '基于未来废土档案系列',
  },
  {
    name: '科幻战争：指挥官',
    description: '回合制战术对战。指挥原创暗黑科幻战争宇宙中的军团单位，在星际战场中进行战术博弈。每个单位有独立的背景故事。',
    status: '规划中',
    connection: '基于原创暗黑科幻战争宇宙',
  },
  {
    name: '不存在电影的海报生成器',
    description: '创意工具。用户输入电影概念（片名、类型、一句话梗概），AI自动生成一张"不存在的电影海报"与演职员表。可分享到社交媒体。',
    status: '规划中',
    connection: '基于不存在的电影预告片系列',
  },
]

export default function Games() {
  const mvpGame = gameConcepts.find((g) => g.status === '开发中')
  const otherGames = gameConcepts.filter((g) => g.status !== '开发中')

  return (
    <div className="page-section">
      <h1>互动游戏</h1>
      <p className="subtitle">INTERACTIVE GAMES</p>

      <p style={{ color: 'var(--color-muted)', textAlign: 'center', maxWidth: '600px', margin: '0 auto 3rem' }}>
        未央映像局的互动游戏产品线——将AI短片的世界观拓展到可玩的领域。从图鉴收集到策略对战，让观众不仅是观看者，还是参与者。
      </p>

      {/* MVP */}
      {mvpGame && (
        <div style={{
          background: 'linear-gradient(135deg, rgba(200,155,60,0.08) 0%, var(--color-dark) 100%)',
          border: '1px solid rgba(200,155,60,0.25)',
          borderRadius: '4px',
          padding: '2.5rem',
          marginBottom: '3rem',
        }}>
          <div style={{ display: 'flex', gap: '0.75rem', alignItems: 'center', marginBottom: '1rem' }}>
            <span style={{ background: 'var(--color-gold)', color: 'var(--color-deep)', padding: '0.3rem 0.8rem', fontSize: '0.75rem', fontWeight: 700, letterSpacing: '0.05em' }}>
              Phase 1 MVP
            </span>
            <span style={{ color: 'var(--color-gold)', fontSize: '0.8rem', border: '1px solid var(--color-gold)', padding: '0.2rem 0.6rem' }}>
              开发中
            </span>
          </div>
          <h3 style={{ fontFamily: 'var(--font-display)', fontSize: '1.5rem', color: 'var(--color-gold-light)', marginBottom: '0.75rem' }}>
            {mvpGame.name}
          </h3>
          <p style={{ color: 'var(--color-muted)', lineHeight: 1.8, marginBottom: '1rem', maxWidth: '700px' }}>
            {mvpGame.description}
          </p>
          <p style={{ fontSize: '0.85rem', color: 'var(--color-muted)' }}>
            关联内容：{mvpGame.connection}
          </p>
        </div>
      )}

      {/* Other Games */}
      <h2 style={{ color: 'var(--color-gold)', fontSize: '1.1rem', marginBottom: '1.5rem', letterSpacing: '0.08em' }}>
        规划中
      </h2>
      <div className="grid-3" style={{ marginBottom: '3rem' }}>
        {otherGames.map((game) => (
          <div key={game.name} className="card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.75rem' }}>
              <h3 style={{ fontSize: '1rem', margin: 0 }}>{game.name}</h3>
              <span className="tag">{game.status}</span>
            </div>
            <p>{game.description}</p>
            <div style={{ marginTop: '1rem', paddingTop: '0.75rem', borderTop: '1px solid rgba(200,155,60,0.1)', fontSize: '0.8rem', color: 'var(--color-muted)' }}>
              关联内容：{game.connection}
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
        互动游戏开发进度会在此页面持续更新。当前优先开发"多宇宙图鉴解锁"项目。
      </div>
    </div>
  )
}
