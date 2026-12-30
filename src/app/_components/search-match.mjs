// 사이트 내 검색(/search) 매칭 규칙 — 화면과 테스트가 함께 쓰는 순수 함수.
// 규칙
// - 대상: 제목(title), 설명(desc), 태그(tags), 카테고리명(cat)
// - 검색어는 공백으로 나눈 단어마다 따로 보고, 모든 단어가 대상 글에 들어 있어야 결과에 넣는다(AND).
// - 대소문자 무시, 앞뒤·중복 공백 무시, 한글은 부분 일치(단어 중간에 걸려도 찾는다).
// - 유니코드 NFC로 맞춰 조합형/완성형 한글이 섞여도 같게 취급한다.
// - 결과 순서는 입력 순서(ALL_POSTS의 카테고리 순)를 그대로 지킨다.

export function normalizeSearchText(value) {
  return String(value ?? '')
    .normalize('NFC')
    .toLowerCase()
    .replace(/\s+/g, ' ')
    .trim();
}

// 검색어 → 검색 단어 목록(중복 제거). 빈 검색어면 빈 배열.
export function tokenizeQuery(query) {
  const normalized = normalizeSearchText(query);
  if (!normalized) return [];
  const seen = new Set();
  const tokens = [];
  for (const token of normalized.split(' ')) {
    if (token && !seen.has(token)) {
      seen.add(token);
      tokens.push(token);
    }
  }
  return tokens;
}

// 글 하나에서 검색 대상 텍스트를 하나로 합친다.
export function buildSearchHaystack(post) {
  const tags = Array.isArray(post?.tags) ? post.tags.join(' ') : '';
  return normalizeSearchText([post?.title, post?.desc, tags, post?.cat].join(' '));
}

// 검색어가 비어 있으면 결과 없음([])을 돌려준다. "검색어 없음" 화면은 호출부에서 tokenizeQuery로 구분한다.
export function searchPosts(posts, query) {
  const tokens = tokenizeQuery(query);
  if (tokens.length === 0) return [];
  return posts.filter((post) => {
    const haystack = buildSearchHaystack(post);
    return tokens.every((token) => haystack.includes(token));
  });
}
