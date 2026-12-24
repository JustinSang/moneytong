// 공용 인라인 SVG 아이콘 — 이모지 대신 단일 선(stroke) 세트를 쓴다.
// 크기는 부모의 font-size를 따르고, 색은 currentColor를 쓴다.
const ICONS = {
  calculator: <><rect x="5" y="3" width="14" height="18" rx="2" /><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M16 15h0M8 18h6" /></>,
  book: <><path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z" /><path d="M8 4v13" /></>,
  building: <><path d="M4 21h16M6 21V9h12v12M9 9V5h6v4M9 13h2M13 13h2M9 17h2M13 17h2" /></>,
  shield: <><path d="M12 3l7 3v5c0 4.5-2.8 8.3-7 10-4.2-1.7-7-5.5-7-10V6z" /></>,
  home: <><path d="M4 11l8-7 8 7M6 10v10h12V10M10 20v-6h4v6" /></>,
  wallet: <><path d="M4 7a2 2 0 0 1 2-2h12v4M4 7v10a2 2 0 0 0 2 2h14V9H6a2 2 0 0 1-2-2z" /><path d="M16 14h2" /></>,
  receipt: <><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z" /><path d="M9 8h6M9 12h6" /></>,
  bank: <><path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18M3 18h18" /></>,
  chart: <><path d="M4 20V5M4 20h16M8 16v-4M12 16V8M16 16v-7" /></>,
  chartUp: <><path d="M4 20V5M4 20h16M8 16l3-3 4 4 4-6" /></>,
  chartDown: <><path d="M4 20V5M4 20h16M8 9l3 3 4-4 4 4" /></>,
  car: <><path d="M5 16l1.5-6h11L19 16M4 16h16v4h-3v-2H7v2H4zM7 13h1M16 13h1" /></>,
  snowflake: <><path d="M12 3v18M4.5 7.5l15 9M19.5 7.5l-15 9M9 5l3 2 3-2M9 19l3-2 3 2" /></>,
  plug: <><path d="M9 3v5M15 3v5M7 8h10v3a5 5 0 0 1-10 0zM12 16v5" /></>,
  bolt: <><path d="M13 3L5 14h6l-1 7 8-11h-6z" /></>,
  card: <><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 10h18M7 15h3" /></>,
  monitor: <><rect x="3" y="4" width="18" height="12" rx="2" /><path d="M8 20h8M12 16v4" /></>,
  sun: <><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M19 5l-1.5 1.5M6.5 17.5L5 19" /></>,
  moon: <><path d="M20 15.5A8.5 8.5 0 0 1 8.5 4 8.5 8.5 0 1 0 20 15.5z" /></>,
  mail: <><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M4 7l8 6 8-6" /></>,
  download: <><path d="M12 3v12M7 11l5 5 5-5M4 20h16" /></>,
  rss: <><path d="M5 11a8 8 0 0 1 8 8M5 5a14 14 0 0 1 14 14" /><circle cx="6" cy="18" r="1.5" fill="currentColor" stroke="none" /></>,
  star: <><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z" /></>,
  printer: <><path d="M6 9V4h12v5M6 18H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2M6 14h12v7H6z" /></>,
  info: <><circle cx="12" cy="12" r="9" /><path d="M12 11v5M12 8h.01" /></>,
  alert: <><path d="M12 3l10 18H2z" /><path d="M12 9v5M12 17h.01" /></>,
  pin: <><path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11z" /><circle cx="12" cy="10" r="2.5" /></>,
  list: <><path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01" /></>,
  file: <><path d="M6 3h8l4 4v14H6z" /><path d="M14 3v4h4M9 12h6M9 16h6" /></>,
  lock: <><rect x="4" y="10" width="16" height="11" rx="2" /><path d="M8 10V7a4 4 0 0 1 8 0v3" /></>,
  bulb: <><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z" /></>,
  tag: <><path d="M3 12V4h8l10 10-8 8z" /><circle cx="7.5" cy="7.5" r="1.2" /></>,
  search: <><circle cx="11" cy="11" r="7" /><path d="M20 20l-4-4" /></>,
  clock: <><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></>,
  globe: <><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18" /></>,
  check: <><path d="M5 12l4 4L19 6" /></>,
  gift: <><rect x="3" y="8" width="18" height="4" rx="1" /><path d="M5 12v9h14v-9M12 8v13M12 8c-2-4-6-4-6-1s4 1 6 1zM12 8c2-4 6-4 6-1s-4 1-6 1z" /></>,
  trash: <><path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14M10 11v6M14 11v6" /></>,
  refresh: <><path d="M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5" /></>,
  scissors: <><circle cx="6" cy="6" r="3" /><circle cx="6" cy="18" r="3" /><path d="M8.5 8.5L20 20M8.5 15.5L20 4" /></>,
  briefcase: <><rect x="3" y="7" width="18" height="13" rx="2" /><path d="M8 7V4h8v3M3 12h18" /></>,
  ban: <><circle cx="12" cy="12" r="9" /><path d="M5.6 5.6l12.8 12.8" /></>,
  fuel: <><path d="M4 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16M3 21h12M5 9h8M14 8h3l3 3v7a2 2 0 0 1-4 0v-4h-2" /></>,
  leaf: <><path d="M20 4C10 4 5 9 5 16c0 2 1 4 1 4s8-1 11-5c2-2.5 3-6 3-11zM5 20c3-6 7-9 11-11" /></>,
  rocket: <><path d="M12 3c3 2 5 5 5 9l-3 3H10l-3-3c0-4 2-7 5-9zM9 15l-2 5 5-2 5 2-2-5M12 9h.01" /></>,
  bus: <><rect x="5" y="3" width="14" height="15" rx="2" /><path d="M5 11h14M8 18v3M16 18v3M8 15h.01M16 15h.01" /></>,
  graduation: <><path d="M2 9l10-5 10 5-10 5zM6 11v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5M22 9v6" /></>,
  palette: <><path d="M12 3a9 9 0 1 0 0 18c1.7 0 2-1.3 1-2.2-.8-.8-.3-2.3 1-2.3h2a5 5 0 0 0 5-5c0-4.7-4-8.5-9-8.5z" /><circle cx="7.5" cy="10.5" r="1" /><circle cx="10" cy="7" r="1" /><circle cx="14.5" cy="7" r="1" /></>,
  bowl: <><path d="M4 11h16a8 8 0 0 1-16 0zM8 21h8M12 4c0 2-2 2-2 4M15 4c0 2-2 2-2 4" /></>,
  baby: <><circle cx="12" cy="8" r="4" /><path d="M5 21c0-4 3-7 7-7s7 3 7 7M9 8h.01M15 8h.01M10 10c1 .8 3 .8 4 0" /></>,
  hourglass: <><path d="M6 3h12M6 21h12M7 3c0 5 5 6 5 9s-5 4-5 9M17 3c0 5-5 6-5 9s5 4 5 9" /></>,
};

export function stripEmoji(text = '') {
  return String(text)
    .replace(/[\p{Extended_Pictographic}\uFE0F\u200D]/gu, '')
    .replace(/\s{2,}/g, ' ')
    .trim();
}

export default function Icon({ name, className = '', size = '1em' }) {
  const glyph = ICONS[name] || ICONS.info;
  return (
    <span
      className={`ui-icon${className ? ` ${className}` : ''}`}
      style={{ fontSize: size }}
      aria-hidden="true"
    >
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round">
        {glyph}
      </svg>
    </span>
  );
}
