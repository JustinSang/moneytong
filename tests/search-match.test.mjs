import test from 'node:test';
import assert from 'node:assert/strict';
import { tokenizeQuery, buildSearchHaystack, searchPosts } from '../src/app/_components/search-match.mjs';

const POSTS = [
  {
    slug: 'a',
    title: '2027년 귀속 연말정산 부양가족 인적공제 총정리',
    desc: '부양가족 소득금액과 총급여 요건을 정리했습니다.',
    tags: ['tax', 'salary'],
    cat: '세금·복지',
  },
  {
    slug: 'b',
    title: '2027년 국민연금 조기노령연금·연기연금 총정리',
    desc: '감액률과 증액률, 소득 요건을 정리했습니다.',
    tags: ['pension'],
    cat: '세금·복지',
  },
  {
    slug: 'c',
    title: 'DCC 계산기: 해외 원화 결제 3~8% 추가 부담',
    desc: '원화 결제 추가 부담을 계산합니다.',
    tags: ['card', 'calculator'],
    cat: '생활금융 계산기',
    calc: true,
  },
];

test('공백으로 나눈 단어마다 토큰을 만들고 중복·앞뒤 공백을 정리한다', () => {
  assert.deepEqual(tokenizeQuery('  연말정산   부담 연말정산 '), ['연말정산', '부담']);
  assert.deepEqual(tokenizeQuery('   '), []);
  assert.deepEqual(tokenizeQuery(null), []);
});

test('대소문자를 무시하고 한글은 부분 일치로 찾는다', () => {
  assert.deepEqual(searchPosts(POSTS, 'DCC').map((p) => p.slug), ['c']);
  assert.deepEqual(searchPosts(POSTS, 'dcc').map((p) => p.slug), ['c']);
  assert.deepEqual(searchPosts(POSTS, '연금').map((p) => p.slug), ['b']);
  assert.deepEqual(searchPosts(POSTS, '연기연금').map((p) => p.slug), ['b']);
  assert.deepEqual(searchPosts(POSTS, '정리했').map((p) => p.slug), ['a', 'b']); // 단어 중간 부분 일치
});

test('여러 단어는 모두 포함하는 글만 남긴다(AND)', () => {
  assert.deepEqual(searchPosts(POSTS, '연말정산 부담').map((p) => p.slug), []);
  assert.deepEqual(searchPosts(POSTS, '연말정산 부양가족').map((p) => p.slug), ['a']);
  assert.deepEqual(searchPosts(POSTS, '결제 부담').map((p) => p.slug), ['c']);
});

test('설명·태그·카테고리명도 검색 대상이다', () => {
  assert.deepEqual(searchPosts(POSTS, '소득금액').map((p) => p.slug), ['a']); // 설명
  assert.deepEqual(searchPosts(POSTS, 'calculator').map((p) => p.slug), ['c']); // 태그
  assert.deepEqual(searchPosts(POSTS, '생활금융').map((p) => p.slug), ['c']); // 카테고리명
  assert.deepEqual(searchPosts(POSTS, '복지').map((p) => p.slug), ['a', 'b']); // 카테고리명
});

test('검색어가 비어 있으면 결과를 돌려주지 않는다', () => {
  assert.deepEqual(searchPosts(POSTS, ''), []);
  assert.deepEqual(searchPosts(POSTS, '   '), []);
});

test('매칭 텍스트는 제목·설명·태그·카테고리명을 합쳐 소문자로 만든다', () => {
  const hay = buildSearchHaystack(POSTS[0]);
  assert.ok(hay.includes('연말정산'));
  assert.ok(hay.includes('tax salary'));
  assert.ok(hay.includes('세금·복지'));
});
