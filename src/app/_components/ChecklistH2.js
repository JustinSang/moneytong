import Link from 'next/link';
import PrintButton from './PrintButton';
import { H2_CHECKLIST } from '../_data/checklists';

// 2027년 하반기 세금·금융 체크리스트 — 인쇄해 1~2장으로 쓰도록 만든 도구 페이지.
// 일정·수치는 _data/checklists.js 한 곳에서 관리하고, 계산기 허브도 같은 데이터를 쓴다.
export default function ChecklistH2() {
  const c = H2_CHECKLIST;
  const breadcrumbSchema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: 'https://moneytong.com' },
      { '@type': 'ListItem', position: 2, name: '세금 일정 체크리스트', item: `https://moneytong.com${c.href}` },
      { '@type': 'ListItem', position: 3, name: c.title, item: `https://moneytong.com${c.href}` },
    ],
  };
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <article className="post post--guide checklist-page">
        <header className="checklist-head">
          <span className="checklist-kicker">세금 일정 체크리스트 · {c.updated} 기준</span>
          <h1>{c.title}</h1>
          <p className="checklist-sub">8월 성실신고 분납부터 12월 13월의 월급까지, 인쇄해 책상에 붙여 두는 1~2장 요약</p>
        </header>

        <div className="checklist-toolbar checklist-screen-only">
          <PrintButton />
          <a className="checklist-pdf-btn" href={c.pdf} download>
            📄 PDF 내려받기
          </a>
          <a className="checklist-pdf-btn" href="/downloads/2028-january-paycheck-checklist.pdf" download>
            📄 2028년 1월 월급·연말정산 PDF
          </a>
          <span className="checklist-toolbar-note">PDF가 열리지 않으면 인쇄 화면에서 ‘PDF로 저장’을 선택하세요.</span>
        </div>

        <p className="checklist-intro">{c.intro}</p>

        <div className="callout checklist-notice" role="note">
          <span className="ic" aria-hidden>📌</span>
          <div>
            <strong>인쇄 전에 확인하세요</strong>
            <p>
              2028년 최저임금과 2028년 건강보험료율은 {c.updated} 기준으로 정해지지 않았습니다. 모든 날짜와 금액은 지자체
              고지서와 국세청 안내로 최종 확인하세요.
            </p>
          </div>
        </div>

        <div className="checklist-grid">
          {c.months.map((m) => (
            <section key={m.id} id={`month-${m.id}`} className="checklist-month" aria-label={`${m.month} ${m.title}`}>
              <div className="checklist-month-head">
                <span className="checklist-month-label">{m.month}</span>
                <h2>{m.title}</h2>
              </div>
              <ul className="checklist-dates">
                {m.items.map((it) => (
                  <li key={it.when}>
                    <strong>{it.when}</strong> {it.what}
                    {it.href && (
                      <>
                        {' '}
                        <a className="checklist-more" href={it.href}>자세히 보기 →</a>
                      </>
                    )}
                  </li>
                ))}
              </ul>
              <p className="checklist-prep-title">준비물 체크</p>
              <ul className="checklist-checks">
                {m.prep.map((p) => (
                  <li key={p}>
                    <label>
                      <input type="checkbox" />
                      <span>{p}</span>
                    </label>
                  </li>
                ))}
              </ul>
              {m.caution && <p className="checklist-caution">{m.caution}</p>}
              <p className="checklist-source">
                지자체 고지서·국세청 안내로 최종 확인 ·{' '}
                {m.links.map((l, i) => (
                  <span key={l.href}>
                    {i > 0 && ' · '}
                    <a href={l.href}>{l.label}</a>
                  </span>
                ))}
              </p>
            </section>
          ))}
        </div>

        <section className="checklist-next">
          <h2>{c.next.title}</h2>
          <ul>
            {c.next.items.map((t) => (
              <li key={t}>{t}</li>
            ))}
          </ul>
        </section>

        <section className="checklist-verify">
          <h2>확인할 것</h2>
          <ul>
            {c.verify.map((t) => (
              <li key={t}>{t}</li>
            ))}
          </ul>
        </section>

        <p className="checklist-related checklist-screen-only">
          계산기와 함께 보기: <Link href="/blog/salary-calculator">연봉 실수령액 계산기</Link> ·{' '}
          <Link href="/blog/property-tax-calculator">재산세 계산기</Link> ·{' '}
          <Link href="/calculators">계산기 허브의 2027년 하반기 세금 일정</Link> ·{' '}
          <Link href="/calendar/2027">2027년 세금·신고·금융 달력</Link>
        </p>

        <p className="checklist-notice-line checklist-screen-only">
          새 글을 받아보는 방법은 <Link href="/subscribe">RSS·이메일 알림 안내</Link>에서 확인하세요. 이메일 뉴스레터 자동 발송은 아직 준비 중입니다.
        </p>

        <p className="checklist-print-note">머니통 · moneytong.com{c.href} · {c.updated} 기준</p>
      </article>
    </>
  );
}
