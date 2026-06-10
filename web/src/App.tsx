import { Routes, Route, NavLink, Link } from 'react-router-dom'
import Home from './pages/Home'
import Works from './pages/Works'
import Series from './pages/Series'
import Codex from './pages/Codex'
import BehindScenes from './pages/BehindScenes'
import Games from './pages/Games'
import Contact from './pages/Contact'
import Dashboard from './pages/Dashboard'

const navItems = [
  { path: '/', label: '首页' },
  { path: '/works', label: '作品' },
  { path: '/series', label: '系列' },
  { path: '/codex', label: '图鉴' },
  { path: '/behind-scenes', label: '幕后' },
  { path: '/games', label: '互动' },
  { path: '/contact', label: '合作' },
]

export default function App() {
  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <nav className="navbar">
        <Link to="/" className="navbar-brand">
          未央映像局
          <small>WEIYANG VISION STUDIO</small>
        </Link>
        <ul className="navbar-links">
          {navItems.map((item) => (
            <li key={item.path}>
              <NavLink
                to={item.path}
                end={item.path === '/'}
                className={({ isActive }) => (isActive ? 'active' : '')}
              >
                {item.label}
              </NavLink>
            </li>
          ))}
        </ul>
      </nav>

      <main style={{ flex: 1 }}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/works" element={<Works />} />
          <Route path="/series" element={<Series />} />
          <Route path="/codex" element={<Codex />} />
          <Route path="/behind-scenes" element={<BehindScenes />} />
          <Route path="/games" element={<Games />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/dashboard" element={<Dashboard />} />
        </Routes>
      </main>

      <footer className="footer">
        <div className="footer-brand">未央映像局</div>
        <small>Weiyang Vision Studio &copy; {new Date().getFullYear()} &mdash; 用AI拍一些现实里拍不出来的故事</small>
      </footer>
    </div>
  )
}
