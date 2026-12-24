import Link from 'next/link';
import { CALCULATORS, CALCULATOR_HUB } from '../_data/calculators';
import { SERIES } from '../_data/series';
import { H2_CHECKLIST } from '../_data/checklists';
import Icon from './Icon';
import MetaText from './MetaText';

// 계산기 허브 — 시리즈 허브(SeriesHub)와 같은 카드·히어로·목차 스타일을 재사용한다.
export default function CalculatorHub() {
  const guideCount = CALCULATORS.filter((item) => item.kind === 'guide').length;
  const calcCount = CALCULATORS.length - guideCount;
  const collectionSchema = {
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    name: CALCULATOR_HUB.title,
    description:
      `급여·퇴직금·대출·예금·취득세·재산세·자동차세·전기요금·DCC까지 머니통 계산기 ${CALCULATORS.length}개를 한 곳에서 확인하세요.`,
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
          <span className="post-meta"><MetaText text={`기준일 ${CALCULATOR_HUB.updated} · 머니통`} /></span>
          <span className="reading-time">계산기 허브</span>
          <span className="last-updated">계산기 {CALCULATORS.length}개</span>
        </div>
        <div className="hero-card">
          <span className="tag">머니통 계산기</span>
          <p className="big">
            돈이 새는 곳,<br />
            <em>숫자로 먼저 확인</em>
          </p>
          <p className="sub">급여·퇴직금·대출·세금·전기요금까지 계산기 {CALCULATORS.length}개를 한 곳에 모았습니다.</p>
        </div>
        <p className="series-hub-intro">
          연봉 실수령액, 퇴직금, 대출 상환액, 예금 이자, 취득세·재산세·자동차세, 상가 전기요금과 해외결제 DCC까지
          하나씩 계산해 볼 수 있습니다. 궁금한 계산기를 고르면 입력 항목과 계산 기준을 설명한 글에서 바로 계산할 수 있습니다.
        </p>

        <div className="callout calculator-hub-disclaimer" role="note">
          <Icon name="alert" className="ic" />
          <div>
            <strong>참고용 안내</strong>
            <p>{CALCULATOR_HUB.disclaimer} 각 계산기는 입력한 가정과 공개된 요율을 바탕으로 한 추정치이며, 실제 고지서·급여명세서·금융기관 안내를 확인하세요.</p>
          </div>
        </div>

        <section className="series-group" aria-label="계산기 목록">
          <h2>계산기 {CALCULATORS.length}개</h2>
          <p className="series-group-desc">
            입력형 계산기 {calcCount}개와 상가 계약전력 안내 {guideCount}개, 총 {CALCULATORS.length}개입니다. 카드를 누르면 해당 계산기와 계산 기준 설명으로 이동합니다.
          </p>
          <div className="blog-post-grid calculator-grid">
            {CALCULATORS.map((item) => (
              <Link key={item.slug} href={`/blog/${item.slug}`} className="blog-post-card calculator-card">
                <div className="calculator-card-top">
                  <span className="calculator-card-icon"><Icon name={item.icon} /></span>
                  <span className="series-card-label">{item.tag}</span>
                </div>
                <h3>{item.name}</h3>
                <p className="blog-post-card-desc">{item.desc}</p>
                <div className="blog-post-card-meta">
                  <span>계산기</span>
                  <span>바로 계산하기</span>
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
                  <strong className="rel-card-title">{series.title}</strong>
                  <span className="rel-card-why">{series.subtitle}</span>
                </Link>
              ))}
            </div>
          </section>
        )}

        <section className="series-group calculator-hub-schedule" aria-label="계산기와 함께 보는 2027년 하반기 세금 일정">
          <h2>계산기와 함께 보는 2027년 하반기 세금 일정</h2>
          <p className="series-group-desc">
            2027년 8~12월 세금 일정을 월별로 정리했습니다. 일정을 확인한 뒤 급여·재산세 계산기로 예상 금액을 계산해 보고,
            체크리스트로 준비물을 점검하세요. 모든 날짜는 지자체 고지서·국세청 안내로 최종 확인하세요.
          </p>
          <div className="rel-cards calculator-schedule-cards">
            {H2_CHECKLIST.months.map((m) => (
              <div key={m.id} className="rel-card schedule-card">
                <span className="series-highlight-date">{m.month} · {m.title}</span>
                <ul className="schedule-card-list">
                  {m.items.map((it) => (
                    <li key={it.when}>
                      <b>{it.when}</b> {it.brief}
                    </li>
                  ))}
                </ul>
                <div className="schedule-card-links">
                  {m.links.map((l) => (
                    <Link key={l.href} href={l.href}>{l.label}</Link>
                  ))}
                  <Link href={`${H2_CHECKLIST.href}#month-${m.id}`}>체크리스트에서 준비물 보기</Link>
                </div>
              </div>
            ))}
          </div>
          <h3 className="calculator-hub-subhead">세금 일정 체크리스트</h3>
          <div className="rel-cards calculator-checklist-cards">
            <Link className="rel-card" href={H2_CHECKLIST.href}>
              <strong className="rel-card-title">{H2_CHECKLIST.title}</strong>
              <span className="rel-card-why">8~12월 일정과 준비물 체크박스를 인쇄용 1~2장으로 정리했습니다. 2026년 12월 24일 기준.</span>
            </Link>
            <a className="rel-card" href={H2_CHECKLIST.pdf}>
              <strong className="rel-card-title">체크리스트 PDF 내려받기</strong>
              <span className="rel-card-why">A4 인쇄용 PDF · 2026년 12월 24일 기준</span>
            </a>
            <a className="rel-card" href="/downloads/2028-january-paycheck-checklist.pdf" download>
              <strong className="rel-card-title">2028년 1월 월급·연말정산 체크리스트 PDF</strong>
              <span className="rel-card-why">A4 1장 · 2027년 귀속 연말정산·2028년 1월 급여명세서·1~2월 세금 일정 · 2026년 12월 24일 기준</span>
            </a>
          </div>
        </section>
      </article>
    </>
  );
}
