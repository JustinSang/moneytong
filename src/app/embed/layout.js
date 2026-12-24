import './embed.css';

// 계산기 임베드 전용 레이아웃 — 루트 레이아웃의 내비·푸터·광고는 embed.css로 숨긴다.
export default function EmbedLayout({ children }) {
  return children;
}
