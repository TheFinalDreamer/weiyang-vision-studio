import { Link } from 'react-router-dom'

export default function Footer() {
  return (
    <footer className="footer">
      <div className="footer-inner">
        <div className="footer-col">
          <h4>关于我们</h4>
          <p className="footer-text">
            未央映像局是一个AI幻想影像厂牌。
            我们用AI拍一些现实里拍不出来的故事。
          </p>
          <p className="footer-text">
            抖音号：45093223350
          </p>
        </div>
        <div className="footer-col">
          <h4>系列宇宙</h4>
          <Link to="/series" className="footer-link">山海经异兽档案</Link>
          <Link to="/series" className="footer-link">西游异闻录</Link>
          <Link to="/series" className="footer-link">日本规则怪谈</Link>
          <Link to="/series" className="footer-link">原创暗黑科幻战争宇宙</Link>
        </div>
        <div className="footer-col">
          <h4>联系方式</h4>
          <p className="footer-text">
            搜索"未央映像局"关注我们的抖音
          </p>
          <Link to="/contact" className="footer-link">商业合作</Link>
          <Link to="/behind-the-scenes" className="footer-link">幕后流程</Link>
        </div>
      </div>
      <div className="footer-bottom">
        <p>&copy; 2026 未央映像局 Weiyang Vision Studio. All rights reserved.</p>
      </div>
    </footer>
  )
}
