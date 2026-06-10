export interface CodexEntry {
  id: string
  name: string
  type: string
  seriesId: string
  description: string
  visualKeywords: string[]
}

interface CodexCardProps {
  entry: CodexEntry
  onClick?: () => void
}

const typeLabels: Record<string, string> = {
  beast: '异兽',
  god: '神',
  demon: '妖',
  monster: '怪物',
  anomaly: '异常实体',
  legion: '军团单位',
  character: '原创角色',
  location: '地点',
  artifact: '神器',
}

export default function CodexCard({ entry, onClick }: CodexCardProps) {
  return (
    <div className="codex-card" onClick={onClick}>
      <div className="codex-card-type">
        <span className="codex-type-badge">{typeLabels[entry.type] || entry.type}</span>
      </div>
      <h3 className="codex-card-name">{entry.name}</h3>
      <p className="codex-card-desc">{entry.description?.slice(0, 80) || ''}</p>
      <div className="codex-card-keywords">
        {entry.visualKeywords?.slice(0, 4).map((kw: string) => (
          <span key={kw} className="keyword">{kw}</span>
        ))}
      </div>
    </div>
  )
}
