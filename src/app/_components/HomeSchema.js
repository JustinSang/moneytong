// 홈(/) 전용 구조화 데이터 — 사이트·운영 주체를 명시해 검색·AI 답변에서 "머니통"이라는 출처를 알아보게 한다.
// layout.js를 건드리지 않고 홈에서만 렌더한다.
const SITE = 'https://moneytong.com';

const website = {
  '@context': 'https://schema.org',
  '@type': 'WebSite',
  '@id': `${SITE}/#website`,
  url: SITE,
  name: '머니통',
  alternateName: ['MoneyTong', 'moneytong.com'],
  description:
    '세금·연말정산·건강보험·연금·정부지원금·주택세금을 공식 자료 기준으로 정리하고 무료 생활금융 계산기를 제공하는 한국어 정보 사이트.',
  inLanguage: 'ko-KR',
  publisher: { '@id': `${SITE}/#organization` },
};

const organization = {
  '@context': 'https://schema.org',
  '@type': 'Organization',
  '@id': `${SITE}/#organization`,
  name: '머니통',
  legalName: '유니블솔루션',
  alternateName: 'MoneyTong',
  url: SITE,
  logo: {
    '@type': 'ImageObject',
    url: `${SITE}/images/moneytong-logo-512.png`,
    width: 512,
    height: 512,
  },
  email: 'support@moneytong.com',
  contactPoint: {
    '@type': 'ContactPoint',
    contactType: 'editorial',
    email: 'support@moneytong.com',
    availableLanguage: 'ko',
  },
};

export default function HomeSchema() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(website) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(organization) }} />
    </>
  );
}
