'use client';
// 글 하단 공유 바 — 제목 그대로 공유한다(광고성 문구·가짜 공유 수 없음).
// Web Share API 지원 여부는 마운트 후에만 반영해 서버/클라이언트 마크업이 어긋나지 않게 한다.
import { useCallback, useEffect, useRef, useState } from 'react';

const SITE_URL = 'https://moneytong.com';
const X_SHARE = 'https://twitter.com/intent/tweet';
const FACEBOOK_SHARE = 'https://www.facebook.com/sharer/sharer.php';

// Icon.js와 같은 단일 선(stroke) 스타일. 브랜드 아이콘(X·페이스북)만 채움(filled)을 쓴다.
function Svg({ children, filled = false }) {
  return (
    <svg
      viewBox="0 0 24 24"
      aria-hidden="true"
      focusable="false"
      fill={filled ? 'currentColor' : 'none'}
      stroke={filled ? 'none' : 'currentColor'}
      strokeWidth="1.7"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      {children}
    </svg>
  );
}

const ICON_SHARE = <><path d="M12 15V4M8 7.5L12 3.5l4 4" /><path d="M5 12v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6" /></>;
const ICON_LINK = <><path d="M10 14a4 4 0 0 0 5.7 0l2.6-2.6a4 4 0 0 0-5.7-5.7L11.4 7" /><path d="M14 10a4 4 0 0 0-5.7 0l-2.6 2.6a4 4 0 0 0 5.7 5.7L12.6 17" /></>;
const ICON_CHECK = <path d="M5 12.5l4.2 4.2L19 6.5" />;
const ICON_X = <path d="M18.9 2H22l-7.1 8.1L23 22h-6.6l-5.2-6.8L5.3 22H2.2l7.6-8.7L1 2h6.8l4.7 6.2L18.9 2zm-1.2 18h1.7L7.4 3.8H5.6L17.7 20z" />;
const ICON_FACEBOOK = <path d="M13.5 21v-8h2.7l.4-3.1h-3.1V7.9c0-.9.3-1.5 1.6-1.5h1.6V3.6c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.3H7.5V13h2.8v8h3.2z" />;

// 클립보드 API 우선, 막힌 환경(비보안 컨텍스트·권한 거부)에서는 execCommand로 대체한다.
async function copyText(text) {
  if (typeof navigator !== 'undefined' && navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {
      // 아래 execCommand 대체 경로로 넘어간다.
    }
  }
  try {
    const area = document.createElement('textarea');
    area.value = text;
    area.setAttribute('readonly', '');
    area.style.position = 'fixed';
    area.style.top = '-1000px';
    area.style.opacity = '0';
    document.body.appendChild(area);
    area.select();
    area.setSelectionRange(0, text.length);
    const ok = document.execCommand('copy');
    document.body.removeChild(area);
    return ok;
  } catch (e) {
    return false;
  }
}

export default function ShareBar({ slug, title = '' }) {
  const url = `${SITE_URL}/blog/${slug || ''}`;
  const [canShare, setCanShare] = useState(false);
  const [copied, setCopied] = useState(false);
  const [failed, setFailed] = useState(false);
  const [status, setStatus] = useState('');
  const timerRef = useRef(null);

  useEffect(() => {
    setCanShare(typeof navigator !== 'undefined' && typeof navigator.share === 'function');
    return () => {
      if (timerRef.current) clearTimeout(timerRef.current);
    };
  }, []);

  const copyLink = useCallback(async () => {
    const ok = await copyText(url);
    if (timerRef.current) clearTimeout(timerRef.current);
    if (ok) {
      setFailed(false);
      setCopied(true);
      setStatus('글 주소를 복사했습니다.');
      timerRef.current = setTimeout(() => {
        setCopied(false);
        setStatus('');
      }, 2000);
    } else {
      setCopied(false);
      setFailed(true);
      setStatus('자동 복사가 되지 않아 글 주소를 표시했습니다. 주소를 직접 선택해 복사해 주세요.');
    }
  }, [url]);

  // 카카오톡 SDK는 앱 키가 없어 쓰지 않는다. 기기 기본 공유 창(Web Share)으로 카카오톡·문자 등에 보낸다.
  const handleShare = useCallback(async () => {
    if (typeof navigator === 'undefined' || typeof navigator.share !== 'function') return;
    try {
      await navigator.share({ title, text: title, url });
    } catch (err) {
      if (err && err.name === 'AbortError') return;
      await copyLink();
    }
  }, [copyLink, title, url]);

  if (!slug) return null;

  const xHref = `${X_SHARE}?text=${encodeURIComponent(title)}&url=${encodeURIComponent(url)}`;
  const fbHref = `${FACEBOOK_SHARE}?u=${encodeURIComponent(url)}`;

  return (
    <div className="share-bar" role="group" aria-label="이 글 공유">
      {canShare && (
        <button
          type="button"
          className="share-bar-btn share-bar-btn--primary"
          onClick={handleShare}
          aria-label="카카오톡·문자 등으로 공유"
          title="카카오톡·문자 등으로 공유"
        >
          <Svg>{ICON_SHARE}</Svg>
          <span>공유</span>
        </button>
      )}
      <button
        type="button"
        className={`share-bar-btn${copied ? ' share-bar-btn--done' : ''}`}
        onClick={copyLink}
      >
        <Svg>{copied ? ICON_CHECK : ICON_LINK}</Svg>
        <span>{copied ? '복사됨' : '링크 복사'}</span>
      </button>
      <a
        className="share-bar-btn"
        href={xHref}
        target="_blank"
        rel="noopener noreferrer"
        aria-label="X(트위터)에 공유 (새 창)"
      >
        <Svg filled>{ICON_X}</Svg>
        <span>X</span>
      </a>
      <a
        className="share-bar-btn"
        href={fbHref}
        target="_blank"
        rel="noopener noreferrer"
        aria-label="페이스북에 공유 (새 창)"
      >
        <Svg filled>{ICON_FACEBOOK}</Svg>
        <span>페이스북</span>
      </a>
      <span className="share-bar-status" role="status" aria-live="polite">{status}</span>
      {canShare && (
        <span className="share-bar-note">공유를 누르면 카카오톡·문자 등 기기 공유 창이 열립니다.</span>
      )}
      {failed && <span className="share-bar-url">{url}</span>}
    </div>
  );
}
