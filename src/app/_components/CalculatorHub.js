import Link from 'next/link';
import { CALCULATORS, CALCULATOR_HUB } from '../_data/calculators';
import { SERIES } from '../_data/series';

// 계산기 허브 — 시리즈 허브(SeriesHub)와 같은 카드·히어로·목차 스타일을 재사용한다.
export default function CalculatorHub() {
  const collectionSchema = {
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    name: CALCULATOR_HUB.title,
    description:
      '급여·퇴직금·대출·예금·취득세·재산세·자동차세·전기요금·DCC까지 머니통 계산기 10개를 한 곳에서 확인하세요.',
    url: `https://moneytong.com${CALCULATOR_HUB.href}`,
    dateModified: `${CALCULATOR_HUB.updated}T00:00:00.000Z`,
    inLanguage: 'ko-KR',
    mainEntity: {
      '@type': 'ItemList',
      numberOfItems: CALCULATORS.length,
      itemListElement: CALCULATORS.map((item, index) => ({
        '@type': 'ListItem',
        position: index + 1,
        url: `https://moneytong.com/blog/${item.slug}`,
        name: item.name,
      })),
    },
  };
  const breadcrumbSchema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: 'https://moneytong.com' },
      { '@type': 'ListItem', position: 2, name: '계산기 모음', item: `https://moneytong.com${CALCULATOR_HUB.href}` },
    ],
  };
  const seriesLinks = Object.values(SERIES);

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(collectionSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <article className="post post--guide series-hub calculator-hub">
        <h1>세금·생활금융 계산기 모음</h1>
        <div className="post-meta-row">
          <span className="post-meta">기준일 {CALCULATOR_HUB.updated} · 머니통</span>
          <span className="reading-time">계산기 허브</span>
          <span className="last-updated">계산기 {CALCULATORS.length}개</span>
        </div>
        <div className="hero-card">
          <span className="tag">🧮 머니통 계산기</span>
          <p className="big">
            돈이 새는 곳,<br />
            <em>숫자로 먼저 확인</em>
          </p>
          <p className="sub">급여·퇴직금·대출·세금·전기요금까지 계산기 10개를 한 곳에 모았습니다.</p>
        </div>
        <p className="series-hub-intro">
          연봉 실수령액, 퇴직금, 대출 상환액, 예금 이자, 취득세·재산세·자동차세, 상가 전기요금과 해외결제 DCC까지
          하나씩 계산해 볼 수 있습니다. 궁금한 계산기를 고르면 입력 항목과 계산 기준을 설명한 글에서 바로 계산할 수 있습니다.
        </p>

        <div className="callout calculator-hub-disclaimer" role="note">
          <span className="ic" aria-hidden>⚠️</span>
          <div>
            <strong>참고용 안내</strong>
            <p>{CALCULATOR_HUB.disclaimer} 각 계산기는 입력한 가정과 공개된 요율을 바탕으로 한 추정치이며, 실제 고지서·급여명세서·금융기관 안내를 확인하세요.</p>
          </div>
        </div>

        <section className="series-group" aria-label="계산기 목록">
          <h2>계산기 {CALCULATORS.length}개</h2>
          <p className="series-group-desc">카드를 누르면 해당 계산기와 계산 기준 설명으로 이동합니다.</p>
          <div className="blog-post-grid calculator-grid">
            {CALCULATORS.map((item) => (
              <Link key={item.slug} href={`/blog/${item.slug}`} className="blog-post-card calculator-card">
                <div className="calculator-card-top">
                  <span className="calculator-card-icon" aria-hidden>{item.icon}</span>
                  <span className="series-card-label">{item.tag}</span>
                </div>
                <h3>{item.name}</h3>
                <p className="blog-post-card-desc">{item.desc}</p>
                <div className="blog-post-card-meta">
                  <span>계산기</span>
                  <span>바로 계산하기 →</span>
                </div>
              </Link>
            ))}
          </div>
        </section>

        {seriesLinks.length > 0 && (
          <section className="series-group calculator-hub-series" aria-label="함께 보면 좋은 시리즈">
            <h2>계산기와 함께 보는 시리즈</h2>
            <div className="rel-cards">
              {seriesLinks.map((series) => (
                <Link key={series.id} className="rel-card" href={series.href}>
                  <strong className="rel-card-title">{series.emoji} {series.title}</strong>
                  <span className="rel-card-why">{series.subtitle}</span>
                </Link>
              ))}
            </div>
          </section>
        )}
      </article>
    </>
  );
}
