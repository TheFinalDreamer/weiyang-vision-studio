import { Work } from '../data/works'

interface WorkCardProps {
  work: Work
  onClick?: () => void
}

const statusLabels: Record<string, string> = {
  planned: '规划中',
  in_progress: '制作中',
  completed: '已发布',
}

export default function WorkCard({ work, onClick }: WorkCardProps) {
  return (
    <div className="work-card" onClick={onClick}>
      <div className="work-card-image">
        <div className="work-card-placeholder">
          <span className="work-card-icon">{work.subject?.[0] || '?'}</span>
        </div>
        <span className="work-card-status">
          {statusLabels[work.status] || work.status}
        </span>
      </div>
      <div className="work-card-info">
        <h3 className="work-card-title">{work.title}</h3>
        <p className="work-card-series">{work.series}</p>
        <p className="work-card-desc">{work.description?.slice(0, 60) || ''}</p>
        <div className="work-card-tags">
          {work.tags?.slice(0, 3).map((tag: string) => (
            <span key={tag} className="tag">{tag}</span>
          ))}
        </div>
      </div>
    </div>
  )
}
