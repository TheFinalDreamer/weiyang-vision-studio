interface SectionTitleProps {
  title: string
  subtitle?: string
  align?: 'center' | 'left'
}

export default function SectionTitle({ title, subtitle, align = 'center' }: SectionTitleProps) {
  const isCenter = align === 'center'

  return (
    <div style={{ marginBottom: '2.5rem', textAlign: align }}>
      <div
        style={{
          width: '60px',
          height: '2px',
          background: isCenter
            ? 'linear-gradient(90deg, transparent, var(--gold-dark), transparent)'
            : 'linear-gradient(90deg, var(--gold-dark), transparent)',
          margin: isCenter ? '0.5rem auto 1.5rem' : '0.5rem 0 1.5rem',
        }}
      />
      <h2
        style={{
          fontSize: 'clamp(1.4rem, 3vw, 2rem)',
          fontWeight: 700,
          color: 'var(--text-primary)',
          fontFamily: 'var(--font-serif)',
          letterSpacing: '2px',
          marginBottom: '0.5rem',
        }}
      >
        {title}
      </h2>
      {subtitle && (
        <p
          style={{
            fontSize: '0.95rem',
            color: 'var(--text-muted)',
            fontFamily: 'var(--font-sans)',
            letterSpacing: '1px',
            margin: 0,
          }}
        >
          {subtitle}
        </p>
      )}
    </div>
  )
}
