import { useState, useMemo } from 'react'
import codexList from '../data/codex'

export default function Codex() {
  const [selectedType, setSelectedType] = useState('全部')
  const [searchText, setSearchText] = useState('')

  const typeOptions = ['全部', 'beast', 'god', 'demon', 'monster', 'anomaly']

  const filtered = useMemo(() => {
    return codexList.filter((entry) => {
      if (selectedType !== '全部' && entry.type !== selectedType) return false
      if (searchText.trim()) {
        const q = searchText.trim().toLowerCase()
        if (
          !entry.name.toLowerCase().includes(q) &&
          !entry.description.toLowerCase().includes(q) &&
          !entry.visualKeywords.some((k: string) => k.toLowerCase().includes(q))
        )
          return false
      }
      return true
    })
  }, [selectedType, searchText])

  return (
    <div className="page-section">
      <h1>图鉴</h1>
      <p className="subtitle">CODEX</p>

      {/* Type Filter */}
      <div style={{ marginBottom: '1rem', display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
        <span style={{ color: 'var(--color-muted)', fontSize: '0.85rem' }}>类型：</span>
        {typeOptions.map((cat) => (
          <button
            key={cat}
            onClick={() => setSelectedType(cat)}
            className="btn-gold"
            style={{
              padding: '0.3rem 0.75rem',
              fontSize: '0.75rem',
              background: selectedType === cat ? 'var(--color-gold)' : 'transparent',
              color: selectedType === cat ? 'var(--color-deep)' : 'var(--color-gold-light)',
            }}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Search */}
      <div style={{ marginBottom: '2rem' }}>
        <input
          type="text"
          placeholder="搜索名称、描述、出处..."
          value={searchText}
          onChange={(e) => setSearchText(e.target.value)}
          style={{
            width: '100%',
            maxWidth: '400px',
            padding: '0.6rem 1rem',
            background: 'var(--color-dark)',
            border: '1px solid rgba(200,155,60,0.2)',
            color: 'var(--color-text)',
            fontSize: '0.9rem',
            borderRadius: '4px',
            outline: 'none',
          }}
        />
      </div>

      {/* Entries */}
      {filtered.length > 0 ? (
        <div className="grid-3">
          {filtered.map((entry) => (
            <div key={entry.id} className="card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.75rem' }}>
                <h3>{entry.name}</h3>
                <span className="tag">{entry.type}</span>
              </div>
              <p style={{ marginTop: '0.75rem' }}>{entry.description}</p>
              <div style={{ display: 'flex', gap: '0.4rem', marginTop: '0.75rem', flexWrap: 'wrap' }}>
                {entry.visualKeywords.map((kw: string) => (
                  <span key={kw} className="tag">{kw}</span>
                ))}
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div style={{ textAlign: 'center', padding: '3rem', color: 'var(--color-muted)' }}>
          <p>没有匹配的图鉴条目。</p>
        </div>
      )}
    </div>
  )
}
