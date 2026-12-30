import Link from 'next/link';
import { ALL_POSTS, CATEGORIES } from '../_data/site';
import { searchPosts } from './search-match.mjs';

// 검색어가 없거나 결과가 없을 때 보여 주는 카테고리 바로가기 칩.
// 칩을 누르면 카테고리 이름을 검색어(q)로 넣는다. 검색 규칙이 카테고리명도 대상으로 하므로
// 그 카테고리의 글을 한 번에 모아 볼 수 있고, 주소를 그대로 공유할 수도 있다.
// 옆에 붙는 숫자는 그 검색어로 실제로 나오는 결과 수(검색 규칙으로 계산)라 화면의 결과 수와 일치한다.
export default function SearchCategoryLinks({ heading = '카테고리별로 찾아보기' }) {
  return (
    <div className="mt-search-cats">
      <h2 className="mt-search-subhead">{heading}</h2>
      <ul className="mt-search-chip-list">
        {CATEGORIES.map((cat) => (
          <li key={cat.id}>
            <Link
              href={`/search?q=${encodeURIComponent(cat.label)}`}
              className="mt-chip mt-search-chip"
            >
              {cat.label}
              <span className="mt-chip-count">{searchPosts(ALL_POSTS, cat.label).length}</span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
