'use client';
// 사이트 내 검색 — 정적 export에서도 브라우저에서 ALL_POSTS를 직접 걸러 결과를 보여 준다.
// 주소의 q를 읽어 입력란을 채우고(useSearchParams), 입력할 때마다 주소의 q를 바꿔
// 링크 공유·뒤로가기가 되게 한다(히스토리는 쌓지 않도록 replaceState 사용).
import { useEffect, useMemo, useState } from 'react';
import Link from 'next/link';
import { usePathname, useSearchParams } from 'next/navigation';
import { ALL_POSTS } from '../_data/site';
import { searchPosts, tokenizeQuery } from './search-match.mjs';
import SearchCategoryLinks from './SearchCategoryLinks';

export default function SearchContent() {
  const searchParams = useSearchParams();
  const pathname = usePathname() || '/search';
  const urlQuery = searchParams.get('q') ?? '';
  const [query, setQuery] = useState(urlQuery);

  // 뒤로가기·앞으로가기, 카테고리 칩 링크 이동처럼 주소의 q가 바뀌면 입력란을 맞춘다.
  useEffect(() => {
    setQuery((current) => (current === urlQuery ? current : urlQuery));
  }, [urlQuery]);

  const tokens = useMemo(() => tokenizeQuery(query), [query]);
  const results = useMemo(() => searchPosts(ALL_POSTS, query), [query]);
  const hasQuery = tokens.length > 0;
  const trimmedQuery = query.trim();

  function handleChange(event) {
    const next = event.target.value;
    setQuery(next);
    if (typeof window === 'undefined') return;
    const params = new URLSearchParams(searchParams.toString());
    if (next.trim()) params.set('q', next);
    else params.delete('q');
    const qs = params.toString();
    window.history.replaceState(null, '', qs ? `${pathname}?${qs}` : pathname);
  }

  // 입력하는 동안 이미 결과가 바뀌므로 제출해도 새로고침하지 않는다.
  // (스크립트가 꺼진 환경에서는 form의 action="/search" method="get"이 그대로 동작한다.)
  function handleSubmit(event) {
    event.preventDefault();
  }

  const statusText = !hasQuery
    ? `전체 글 ${ALL_POSTS.length}개`
    : results.length > 0
      ? `검색 결과 ${results.length}개`
      : '검색 결과가 없습니다';

  return (
    <div className="mt-search-body">
      <form
        role="search"
        className="mt-search-form"
        action="/search"
        method="get"
        onSubmit={handleSubmit}
      >
        <label htmlFor="mt-search-input" className="mt-search-label">
          사이트 검색어
        </label>
        <div className="mt-search-field">
          <input
            id="mt-search-input"
            className="mt-search-input"
            type="search"
            name="q"
            value={query}
            onChange={handleChange}
            placeholder="예: 연말정산, 국민연금, 연봉 계산기"
            autoComplete="off"
            autoCapitalize="off"
            spellCheck="false"
            enterKeyHint="search"
            aria-describedby="mt-search-hint"
          />
          <button type="submit" className="mt-search-submit">
            검색
          </button>
        </div>
        <p id="mt-search-hint" className="mt-search-hint">
          제목·설명·태그·카테고리 이름에서 찾습니다. 여러 단어를 넣으면 모든 단어가 들어간 글만 보여 줍니다.
        </p>
      </form>

      <p className="mt-search-status" role="status" aria-live="polite" aria-atomic="true">
        {statusText}
      </p>

      {hasQuery ? (
        results.length > 0 ? (
          <ul className="mt-card-grid mt-search-results" aria-label="검색 결과">
            {results.map((post) => (
              <li key={post.slug} className="mt-search-item">
                <Link href={`/blog/${post.slug}`} className={`mt-card ${post.color}`}>
                  <div className="mt-card-top">
                    <span className="mt-card-cat">{post.cat}</span>
                    {post.calc && <span className="mt-card-calc">계산기</span>}
                  </div>
                  <h3>{post.title}</h3>
                  <p>{post.desc}</p>
                </Link>
              </li>
            ))}
          </ul>
        ) : (
          <div className="mt-search-empty">
            <p className="mt-search-empty-title">‘{trimmedQuery}’에 맞는 글을 찾지 못했습니다.</p>
            <p className="mt-search-empty-desc">
              검색어를 짧게 줄이거나 다른 단어로 찾아보세요. 띄어쓰기로 단어를 나누면 모든 단어가 들어간 글만
              찾습니다.
            </p>
            <SearchCategoryLinks heading="대신 카테고리별로 찾아보기" />
          </div>
        )
      ) : (
        <div className="mt-search-browse">
          <SearchCategoryLinks />
        </div>
      )}
    </div>
  );
}
