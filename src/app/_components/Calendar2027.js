import Link from 'next/link';
import { CALENDAR_2027 } from '../_data/calendar-2027';
import PrintButton from './PrintButton';
import s from './growth.module.css';

const SITE = 'https://moneytong.com';
const BADGE = { 확정: s.badgeOk, 예정: s.badgePlan, 추진: s.badgePush };

function uniqueArticles() {
  const seen = new Set();
  const list = [];
  const push = (href, name) => {
    if (seen.has(href)) return;
    seen.add(href);
    list.push({ href, name });
  };
  CALENDAR_2027.months.forEach((m) => m.items.forEach((it) => push(it.href, it.title)));
  CALENDAR_2027.next.forEach((it) => push(it.href, it.title));
  return list;
}

export default function Calendar2027() {
  const c = CALENDAR_2027;
  const articles = uniqueArticles();
  const total = c.months.reduce((n, m) => n + m.items.length, 0) + c.next.length;

  const breadcrumb = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: SITE },
      { '@type': 'ListItem', position: 2, name: '2027년 세금·금융 달력', item: `${SITE}${c.href}` },
    ],
  };
  const webPage = {
    '@context': 'https://schema.org',
    '@type': 'WebPage',
    '@id': `${SITE}${c.href}#webpage`,
    url: `${SITE}${c.href}`,
    name: '2027년 세금·신고·금융 달력',
    description:
      '2027년 1월부터 12월까지 세금 신고·납부·제도 시행일을 월별로 정리한 달력. 각 날짜는 근거 글과 연결됩니다.',
    inLanguage: 'ko-KR',
    dateModified: c.updated,
    isPartOf: { '@type': 'WebSite', name: '머니통', url: SITE },
    publisher: { '@type': 'Organization', name: '머니통', url: SITE },
    mainEntity: {
      '@type': 'ItemList',
      name: '2027년 세금·금융 달력에 연결된 머니통 글',
      numberOfItems: articles.length,
      itemListElement: articles.map((a, i) => ({
        '@type': 'ListItem',
        position: i + 1,
        name: a.name,
        url: `${SITE}${a.href}`,
      })),
    },
  };
  const faqPage = {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: c.faq.map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };

  return (
    <main className={s.page}>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumb) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(webPage) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqPage) }} />

      <span className={s.kicker}>2027 세금·금융 달력 · {c.updated} 기준</span>
      <h1 className={s.title}>2027년 세금·신고·금융 달력</h1>
      <p className={s.lead}>
        2027년 1월부터 12월까지 챙겨야 할 세금 신고·납부일과 제도 시행일을 월별로 모았습니다. 날짜마다 근거 글이
        연결되어 있고, 공식 일정으로 확정된 것과 기관 예고·국회 논의 단계인 것을 나눠 표시했습니다.
      </p>
      <p className={s.meta}>
        {c.months.length}개월 · {total}개 일정 · 기준일 {c.updated} · 총 {articles.length}개 글 연결
      </p>

      <div className={`${s.toolbar} ${s.noPrint}`}>
        <PrintButton />
        <Link className={s.btn} href="/checklists/2027-h2">
          📋 2027 하반기 체크리스트
        </Link>
        <Link className={`${s.btn} ${s.btnGhost}`} href="/subscribe">
          📡 새 글 받아보기
        </Link>
      </div>

      <ul className={`${s.chips} ${s.noPrint}`} aria-label="월별 바로가기">
        {c.months.map((m) => (
          <li key={m.id}>
            <a className={s.chip} href={`#${m.id}`}>
              {m.month}
            </a>
          </li>
        ))}
        <li>
          <a className={s.chip} href="#next-2028">
            2028년 1~2월
          </a>
        </li>
      </ul>

      <div className={s.note}>
        <strong>확정·예정·추진 표시</strong> — <span className={`${s.badge} ${s.badgeOk}`}>확정</span> 법령·공식
        일정, <span className={`${s.badge} ${s.badgePlan}`}>예정</span> 기관이 예고한 일정,{' '}
        <span className={`${s.badge} ${s.badgePush}`}>추진</span> 정부안·법안 단계로 국회 본회의 전입니다. 실제
        신고·납부는 홈택스·위택스 등 공식 창구 안내를 확인하세요.
      </div>

      {c.months.map((m) => (
        <section key={m.id} id={m.id} className={s.month} aria-label={`2027년 ${m.month}`}>
          <div className={s.monthHead}>
            <span className={s.monthLabel}>2027년 {m.month}</span>
            <span className={s.monthCount}>일정 {m.items.length}개</span>
          </div>
          <p className={s.monthLead}>{m.lead}</p>
          <ul className={s.items}>
            {m.items.map((it, idx) => (
              <li key={`${m.id}-${idx}`} className={s.item}>
                <div className={s.itemDate}>
                  <time dateTime={it.dt}>{it.date}</time>
                </div>
                <div className={s.itemBody}>
                  <p className={s.itemTitle}>{it.title}</p>
                  <div className={s.itemRow}>
                    <span className={`${s.badge} ${BADGE[it.status] || s.badgeOk}`}>{it.status}</span>
                    <Link className={s.more} href={it.href}>
                      자세히 보기 →
                    </Link>
                  </div>
                </div>
              </li>
            ))}
          </ul>
        </section>
      ))}

      <section id="next-2028" className={s.month} aria-label="2028년 1~2월 일정">
        <div className={s.monthHead}>
          <span className={s.monthLabel}>2028년 1~2월</span>
          <span className={s.monthCount}>이어지는 일정 {c.next.length}개</span>
        </div>
        <p className={s.monthLead}>
          2027년 일정은 2028년 1월 연말정산과 부가세 확정신고로 이어집니다. 별도 글에서 정리한 2028년 초 일정입니다.
        </p>
        <ul className={s.items}>
          {c.next.map((it, idx) => (
            <li key={`next-${idx}`} className={s.item}>
              <div className={s.itemDate}>
                <time dateTime={it.dt}>{it.date}</time>
              </div>
              <div className={s.itemBody}>
                <p className={s.itemTitle}>{it.title}</p>
                <div className={s.itemRow}>
                  <Link className={s.more} href={it.href}>
                    자세히 보기 →
                  </Link>
                </div>
              </div>
            </li>
          ))}
        </ul>
      </section>

      <h2 className={s.h2}>자주 묻는 질문</h2>
      <div className={s.faq}>
        {c.faq.map((f) => (
          <div key={f.q} className={s.faqItem}>
            <p className={s.faqQ}>Q. {f.q}</p>
            <p className={s.faqA}>{f.a}</p>
          </div>
        ))}
      </div>

      <h2 className={s.h2}>함께 쓰면 좋은 도구</h2>
      <div className={s.related}>
        <Link className={s.btn} href="/calculators">
          🧮 계산기 11개 모음
        </Link>
        <Link className={s.btn} href="/checklists/2027-h2">
          📋 2027 하반기 체크리스트
        </Link>
        <Link className={s.btn} href="/series/2027-money-guide">
          📚 2027 돈 공부 시리즈
        </Link>
        <Link className={s.btn} href="/widgets">
          🔗 계산기 위젯 붙이기
        </Link>
      </div>
    </main>
  );
}
