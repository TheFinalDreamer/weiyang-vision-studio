import { Series } from '../data/series'

interface SeriesCardProps {
  series: Series
  onClick?: () => void
}

export default function SeriesCard({ series, onClick }: SeriesCardProps) {
  return (
    <div className="series-card" onClick={onClick}>
      <div className="series-card-header">
        <h3 className="series-card-title">{series.title}</h3>
        <span className="series-card-category">{series.category}</span>
      </div>
      <p className="series-card-desc">{series.description?.slice(0, 100) || ''}</p>
      <div className="series-card-footer">
        <span className="series-card-episodes">{series.plannedEpisodes} 集</span>
      </div>
    </div>
  )
}
