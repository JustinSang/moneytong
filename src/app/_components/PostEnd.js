// 글 끝 '이어서 읽기' — 발행일 기준으로 바로 다음(최신) 글과 이전 글을 잇는다.
// 서버 컴포넌트: ALL_POSTS와 POST_DATES만 읽어 정적으로 렌더된다.
import Link from 'next/link';
import { ALL_POSTS } from '../_data/site';
import { POST_DATES } from '../_data/series';

function adjacentPosts(slug) {
  const dated = ALL_POSTS
    .filter((post) => POST_DATES[post.slug])
    .sort((a, b) => POST_DATES[b.slug].localeCompare(POST_DATES[a.slug]));
  const i = dated.findIndex((post) => post.slug === slug);
  if (i < 0) return { newer: null, older: null };
  return { newer: dated[i - 1] || null, older: dated[i + 1] || null };
}

export function PostContinue({ slug }) {
  if (!slug) return null;
  const { newer, older } = adjacentPosts(slug);
  if (!newer && !older) return null;
  return (
    <nav className="post-continue" aria-label="이전 글과 다음 글">
      <div className="post-continue-grid">
        {older && (
          <Link className="post-continue-card" href={`/blog/${older.slug}`} rel="prev">
            <span className="post-continue-dir">이전 글</span>
            <strong className="post-continue-title">{older.title}</strong>
          </Link>
        )}
        {newer && (
          <Link className="post-continue-card post-continue-card--next" href={`/blog/${newer.slug}`} rel="next">
            <span className="post-continue-dir">다음 글</span>
            <strong className="post-continue-title">{newer.title}</strong>
          </Link>
        )}
      </div>
    </nav>
  );
}

// 구독 전환 CTA — 사이트는 이메일 주소를 받지 않으므로(받을 수 없는 메일을 약속하지 않는다)
// 입력란을 두지 않고, 실제로 동작하는 두 갈래(RSS·/subscribe 안내)만 제시한다.
export function SubscribeCta() {
  return (
    <aside className="subscribe-cta" aria-label="새 글 받아보기">
      <p className="subscribe-cta-kicker">머니통 새 글</p>
      <h2 className="subscribe-cta-title">새 글이 올라오면 받아보는 방법</h2>
      <p className="subscribe-cta-body">
        이메일 주소를 모으지 않습니다. RSS 구독, 이메일 알림 신청, 즐겨찾기 중 편한 방법을 고르면 됩니다.
      </p>
      <div className="subscribe-cta-actions">
        <Link className="subscribe-cta-primary" href="/subscribe">새 글 받아보는 방법</Link>
        <a className="subscribe-cta-secondary" href="/rss.xml">RSS 피드 열기</a>
      </div>
    </aside>
  );
}
