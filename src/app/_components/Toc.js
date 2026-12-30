'use client';
// 글 목차 — 데스크톱(≥1024px)에서는 오른쪽 여백의 스티키 목차, 좁은 화면에서는 접어 두는 <details>.
// 목록은 DOM에 한 번만 두고, 화면 폭에 따라 <details>를 열고 닫는다(서버 렌더는 열린 상태).
// 읽는 위치에 따라 현재 섹션 링크에 aria-current="location"을 붙인다(스크롤 스파이).
import { useEffect, useRef, useState } from 'react';

const READING_LINE = 140; // 상단 내비(64px) 아래에 여유를 둔 기준선

export default function Toc({ items }) {
  const [active, setActive] = useState(-1);
  const navRef = useRef(null);
  const foldRef = useRef(null);

  // 화면 폭에 따라 접기/펴기. 사용자가 모바일에서 직접 여닫은 상태는 건드리지 않는다.
  useEffect(() => {
    const fold = foldRef.current;
    if (!fold) return undefined;
    const mq = window.matchMedia('(min-width: 1024px)');
    const apply = () => {
      fold.open = mq.matches;
    };
    apply();
    mq.addEventListener('change', apply);
    return () => mq.removeEventListener('change', apply);
  }, []);

  useEffect(() => {
    const sections = items
      .map((_, i) => document.getElementById(`section-${i}`))
      .filter(Boolean);
    if (sections.length === 0) return undefined;
    let frame = 0;
    const compute = () => {
      frame = 0;
      const doc = document.documentElement;
      const atEnd = window.innerHeight + window.scrollY >= doc.scrollHeight - 4;
      let idx = -1;
      if (atEnd) {
        idx = sections.length - 1;
      } else {
        for (let i = 0; i < sections.length; i += 1) {
          if (sections[i].getBoundingClientRect().top - READING_LINE <= 0) idx = i;
          else break;
        }
      }
      setActive((prev) => (prev === idx ? prev : idx));
    };
    const onScroll = () => {
      if (!frame) frame = window.requestAnimationFrame(compute);
    };
    compute();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    return () => {
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
      if (frame) window.cancelAnimationFrame(frame);
    };
  }, [items]);

  // 목차가 화면보다 길 때, 현재 항목이 목차 안에서만 보이도록 scrollTop을 조정한다(페이지 스크롤은 건드리지 않음).
  useEffect(() => {
    const nav = navRef.current;
    if (!nav || active < 0) return;
    const link = nav.querySelector(`.toc-panel a[href="#section-${active}"]`);
    if (!link || link.getClientRects().length === 0) return;
    const navRect = nav.getBoundingClientRect();
    const linkRect = link.getBoundingClientRect();
    if (linkRect.top < navRect.top + 8) nav.scrollTop += linkRect.top - navRect.top - 8;
    else if (linkRect.bottom > navRect.bottom - 8) nav.scrollTop += linkRect.bottom - navRect.bottom + 8;
  }, [active]);

  return (
    <nav className="toc-nav" aria-label="목차" ref={navRef}>
      <details className="toc-fold" open ref={foldRef}>
        <summary className="toc-summary">
          <span className="toc-summary-label">목차<span className="toc-count">{items.length}개 항목</span></span>
        </summary>
        <div className="toc-panel">
          <strong className="toc-title">목차</strong>
          <ol className="toc-list">
            {items.map((label, i) => (
              <li key={i} className={i === active ? 'is-active' : undefined}>
                <a href={`#section-${i}`} aria-current={i === active ? 'location' : undefined}>{label}</a>
              </li>
            ))}
          </ol>
        </div>
      </details>
    </nav>
  );
}
