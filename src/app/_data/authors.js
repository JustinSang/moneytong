// 저자·검수자 정보를 한 곳에서 관리한다(2026-12-31, 애드센스 플레이북 6장 1번·3.5·3.7절).
// 원칙: 확인된 사실만 적는다. 개인 실명·자격·경력은 공개 승인 전이므로 쓰지 않고,
// 사이트가 실제로 운영하는 팀 명의와 역할만 기록한다. 과장·허위 이력은 적지 않는다.
export const SITE_URL = 'https://moneytong.com';
export const AUTHORS_PATH = '/authors';

export const AUTHORS = {
  editorial: {
    slug: 'moneytong-editorial',
    name: '머니통 편집팀',
    role: '작성',
    summary: '생활금융 리서치와 공식 문서 대조를 맡는 머니통의 집필 명의입니다.',
    description:
      '머니통 편집팀은 세금·4대보험·연금·주택금융·정부지원금 정보를 법령과 공공기관 자료와 대조해 정리하는 머니통의 집필 명의입니다.',
    duties: [
      '법령, 정부 부처 보도자료, 공공기관 원문을 확인하고 기준일을 기록합니다.',
      '본문·표·계산 예시의 숫자를 검증 스크립트로 다시 계산합니다.',
      '발행 전 제목·요약·표·출처가 서로 맞는지 대조합니다.',
    ],
    where:
      '머니통의 모든 글 상단 byline과 Article 스키마의 author(Person)에 작성 명의로 표시됩니다.',
  },
  reviewer: {
    slug: 'moneytong-review-desk',
    name: '머니통 검수 데스크',
    role: '검수',
    summary: '발행 전 공식 자료 대조와 검증 결과를 확인하는 머니통의 검수 명의입니다.',
    description:
      '머니통 검수 데스크는 발행 전 글의 공식 출처, 수치, 기준일을 다시 확인하는 머니통의 검수 명의입니다.',
    duties: [
      '본문의 수치와 공식 출처 링크가 서로 맞는지 다시 확인합니다.',
      '계산 예시·표의 합계와 세율·기준일이 최신인지 확인합니다.',
      '검수일을 기록하고, 고칠 부분이 있으면 정정 절차로 넘깁니다.',
    ],
    where:
      '머니통의 모든 글 상단 byline과 Article 스키마의 reviewedBy(Person)에 검수 명의로 표시됩니다.',
  },
};

export const AUTHOR_LIST = [AUTHORS.editorial, AUTHORS.reviewer];
export const ARTICLE_AUTHOR = AUTHORS.editorial;
export const ARTICLE_REVIEWER = AUTHORS.reviewer;

export function getAuthor(slug) {
  return AUTHOR_LIST.find((profile) => profile.slug === slug) || null;
}

export function authorPath(profile) {
  return `${AUTHORS_PATH}/${profile.slug}`;
}

// Article 스키마의 author·reviewedBy에 넣는 Person 참조.
export function personRef(profile) {
  return {
    '@type': 'Person',
    '@id': `${SITE_URL}${authorPath(profile)}#person`,
    name: profile.name,
    url: `${SITE_URL}${authorPath(profile)}`,
    description: profile.description,
  };
}

// /authors·/authors/[slug] 페이지에 넣는 독립 Person JSON-LD.
export function personSchema(profile) {
  return {
    '@context': 'https://schema.org',
    ...personRef(profile),
    worksFor: { '@type': 'Organization', name: '머니통', url: SITE_URL },
  };
}

// 검수일은 글의 lastModified를 쓰고, 없으면 postMeta의 기준일을 쓴다.
export function getReviewDate(model) {
  if (!model) return '';
  if (model.lastModified) return model.lastModified;
  if (model.postMeta) return String(model.postMeta).split(' · ')[0];
  return '';
}
