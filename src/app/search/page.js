import { Suspense } from 'react';
import { ALL_POSTS } from '../_data/site';
import SearchContent from '../_components/SearchContent';
import SearchCategoryLinks from '../_components/SearchCategoryLinks';

const SEARCH_TITLE = '머니통 검색 | 세금·4대보험·연금·계산기 찾기';
const SEARCH_DESC =
  '머니통의 세금·4대보험·연금·정부지원금·계산기 글을 제목, 설명, 태그, 카테고리로 찾아보세요. 연말정산, 국민연금, 건강보험료처럼 찾고 싶은 단어를 넣으면 관련 글과 계산기를 바로 보여 드립니다.';

export const metadata = {
  title: { absolute: SEARCH_TITLE },
  description: SEARCH_DESC,
  alternates: { canonical: '/search' },
  robots: { index: true, follow: true },
  openGraph: {
    title: '머니통 검색: 세금·4대보험·연금·계산기 찾기',
    description: '제목·설명·태그·카테고리로 머니통의 세금·4대보험·연금·계산기 글을 찾아보세요.',
    url: 'https://moneytong.com/search',
    type: 'website',
    siteName: '머니통',
    locale: 'ko_KR',
  },
};

const breadcrumbSchema = {
  '@context': 'https://schema.org',
  '@type': 'BreadcrumbList',
  itemListElement: [
    { '@type': 'ListItem', position: 1, name: '홈', item: 'https://moneytong.com' },
    { '@type': 'ListItem', position: 2, name: '검색', item: 'https://moneytong.com/search' },
  ],
};

// useSearchParams는 정적 export에서 Suspense 경계가 있어야 빌드가 된다.
// 경계 밖(fallback)에도 검색 페이지의 제목과 카테고리 링크를 그대로 두어
// 정적 HTML만 읽어도 페이지 내용과 내부링크가 남게 한다.
function SearchFallback() {
  return (
    <div className="mt-search-body">
      <p className="mt-search-status" role="status">
        전체 글 {ALL_POSTS.length}개
      </p>
      <div className="mt-search-browse">
        <SearchCategoryLinks />
      </div>
    </div>
  );
}

export default function SearchPage() {
  return (
    <div className="mt-search">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }}
      />
      <header className="mt-search-head">
        <h1>머니통 검색</h1>
        <p className="mt-search-lead">
          세금·4대보험·연금·정부지원금·생활금융 계산기 글을 제목, 설명, 태그, 카테고리로 찾아보세요.
        </p>
      </header>
      <Suspense fallback={<SearchFallback />}>
        <SearchContent />
      </Suspense>
      <noscript>
        <p className="mt-search-noscript">
          검색 입력과 결과는 자바스크립트가 켜진 브라우저에서 동작합니다. 카테고리별 바로가기 링크로도 글을
          찾아볼 수 있습니다.
        </p>
      </noscript>
    </div>
  );
}
