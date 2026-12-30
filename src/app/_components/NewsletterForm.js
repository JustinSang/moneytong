'use client';

import { useState } from 'react';

// 홈 업데이트 알림 영역 — 이메일을 받지 않고 PDF 다운로드·RSS·업데이트 안내만 제공한다.
export default function NewsletterForm() {
  const [bookmarkHint, setBookmarkHint] = useState(false);

  return (
    <div className="v2-update-box">
      <div className="v2-update-actions">
        <a className="v2-update-btn" href="/downloads/2028-january-paycheck-checklist.pdf" download>
          2028년 1월 체크리스트 PDF 다운로드
        </a>
        <a className="v2-update-btn v2-update-btn--ghost" href="/rss.xml">
          RSS 구독
        </a>
      </div>
      <p className="v2-update-note">
        이메일 뉴스레터는 아직 발송하지 않습니다.{' '}
        <span style={{ whiteSpace: 'nowrap' }}>2027년 8월·9월·12월</span> 업데이트 때만 이 페이지와 RSS에 새 소식을
        올리며, 이메일 주소는 받지 않습니다.
      </p>
      <button
        type="button"
        className="v2-bookmark-btn"
        aria-expanded={bookmarkHint}
        onClick={() => setBookmarkHint(true)}
      >
        머니통 즐겨찾기(북마크) 추가
      </button>
      <small className="v2-bookmark-note" role="status" aria-live="polite">
        {bookmarkHint
          ? '지금 이 페이지가 열려 있습니다. 주소창 옆 별표 또는 Ctrl+D (Mac은 Cmd+D)를 누르면 즐겨찾기에 추가됩니다.'
          : 'Ctrl+D (Mac은 Cmd+D)로 등록하고 필요할 때마다 확인하세요'}
      </small>
      <p className="v2-update-note" style={{ marginTop: '10px' }}>
        <a href="/subscribe" style={{ textDecoration: 'underline' }}>새 글 받아보는 방법 보기</a>
        {', '}
        <a href="/calendar/2027" style={{ textDecoration: 'underline' }}>2027 세금 달력</a>
        {', '}
        <a href="/widgets" style={{ textDecoration: 'underline' }}>계산기 위젯 붙이기</a>
      </p>
    </div>
  );
}
