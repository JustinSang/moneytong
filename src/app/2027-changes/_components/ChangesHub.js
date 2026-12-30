import Link from 'next/link';
import { ALL_POSTS } from '../../_data/site';
import { POST_DATES } from '../../_data/series';
import Breadcrumb, { breadcrumbSchema } from '../../_components/Breadcrumb';
import g from '../../_components/growth.module.css';
import s from './changes.module.css';
import {
  BASIS_DATE,
  PAGE_TITLE,
  PAGE_DESCRIPTION,
  CONFIRMED_ROWS,
  TOPIC_GROUPS,
  SCHEDULE_ROWS,
  PENDING_ITEMS,
  CALCULATORS,
  FAQ,
} from './changesData';

const POST_BY_SLUG = new Map(ALL_POSTS.map((post) => [post.slug, post]));
const SITE_URL = 'https://moneytong.com';

function slugFromHref(href) {
  return href.startsWith('/blog/') ? href.slice('/blog/'.length) : null;
}

// 이 페이지가 실제로 연결하는 글 목록(중복 제거). CollectionPage의 ItemList에 쓴다.
function linkedSlugs() {
  const seen = new Set();
  const add = (href) => {
    const slug = slugFromHref(href);
    if (slug && POST_BY_SLUG.has(slug)) seen.add(slug);
  };
  CONFIRMED_ROWS.forEach((row) => add(row.href));
  TOPIC_GROUPS.forEach((group) => group.slugs.forEach((slug) => add(`/blog/${slug}`)));
  SCHEDULE_ROWS.forEach((row) => add(row.href));
  CALCULATORS.forEach((item) => add(item.href));
  PENDING_ITEMS.forEach((item) => item.sources.forEach((src) => add(src.href)));
  FAQ.forEach((item) => item.sources.forEach((src) => add(src.href)));
  return [...seen];
}

const LINKED_SLUGS = linkedSlugs();

const BREADCRUMB_ITEMS = [{ name: '홈', href: '/' }, { name: '2027년 변경 총정리' }];

const collectionSchema = {
  '@context': 'https://schema.org',
  '@type': 'CollectionPage',
  name: PAGE_TITLE,
  description: PAGE_DESCRIPTION,
  url: `${SITE_URL}/2027-changes`,
  dateModified: `${BASIS_DATE}T00:00:00.000Z`,
  inLanguage: 'ko-KR',
  isPartOf: { '@type': 'WebSite', name: '머니통', url: SITE_URL },
  mainEntity: {
    '@type': 'ItemList',
    numberOfItems: LINKED_SLUGS.length,
    itemListElement: LINKED_SLUGS.map((slug, index) => ({
      '@type': 'ListItem',
      position: index + 1,
      url: `${SITE_URL}/blog/${slug}`,
      name: POST_BY_SLUG.get(slug).title,
    })),
  },
};

const faqSchema = {
  '@context': 'https://schema.org',
  '@type': 'FAQPage',
  mainEntity: FAQ.map((item) => ({
    '@type': 'Question',
    name: item.q,
    acceptedAnswer: {
      '@type': 'Answer',
      text: `${item.a} 근거: ${item.sources.map((src) => src.label).join(', ')}`,
    },
  })),
};

function SourceLinks({ sources }) {
  return (
    <span className={s.sources}>
      {sources.map((src, index) => (
        <span key={src.href}>
          {index > 0 ? ', ' : ''}
          <Link href={src.href}>{src.label}</Link>
        </span>
      ))}
    </span>
  );
}

export default function ChangesHub() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(collectionSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqSchema) }} />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema(BREADCRUMB_ITEMS)) }}
      />
      <article className="post post--guide series-hub">
        <Breadcrumb items={BREADCRUMB_ITEMS} />
        <h1>{PAGE_TITLE}</h1>
        <div className="post-meta-row">
          <span className="post-meta">기준일 {BASIS_DATE} · 머니통</span>
          <span className="reading-time">2027년 연간 허브</span>
          <span className="last-updated">근거 글 {LINKED_SLUGS.length}개 연결</span>
        </div>
        <div className="hero-card">
          <span className="tag">2027년 변경 총정리 · 기준일 {BASIS_DATE}</span>
          <p
            className="big"
            dangerouslySetInnerHTML={{ __html: '2027년 1월 1일,<br /><em>월급과 세금</em>에서 달라지는 것' }}
          />
          <p className="sub">
            국민연금 10%, 고용보험 2.0%, 최저임금 10,700원, 외래진료 300회 본인부담 90%, 종합부동산세 실거주 공제
            14억 원까지. 시행이 확인된 것과 표결·공포·고시 전인 것을 나눠 정리했습니다.
          </p>
        </div>
        <p className="series-hub-intro">
          2027년 1월 1일을 전후해 바뀌는 세금, 4대보험, 연금, 복지, 주택 제도를 한 장에 모았습니다. 이 페이지의
          수치와 날짜는 머니통이 2026년 12월 30일까지 공개한 글에서 확인한 것만 옮겼고, 항목마다 근거 글을
          연결했습니다. 법률 공포나 국회 표결이 끝나지 않은 안건은 아래 &lsquo;아직 확정되지 않은 것&rsquo;에 따로
          모았습니다.
        </p>
        <p className="note-inline">
          확인 방법: 요율과 금액은 각 근거 글에 인용된 법률 공포 번호, 시행령, 고시, 부처 보도자료에서 확인한
          값입니다. 시행일이 확인된 항목만 첫 표에 넣었고, 계좌 출시일이나 세부 기준처럼 아직 정해지지 않은
          부분은 표 아래에서 상태와 함께 적었습니다.
        </p>

        <nav className="toc-nav" aria-label="2027년 변경 총정리 목차">
          <strong className="toc-title">이 페이지에서 찾기</strong>
          <ol className="toc-list">
            <li><a href="#confirmed">2027년 1월 1일 확정 시행</a></li>
            <li><a href="#topics">주제별 대표 글</a></li>
            <li><a href="#calendar">2027년 월별 일정</a></li>
            <li><a href="#pending">아직 확정되지 않은 것</a></li>
            <li><a href="#calculators">계산기와 구독</a></li>
            <li><a href="#faq">자주 묻는 질문</a></li>
          </ol>
        </nav>

        <section id="confirmed" className="series-group">
          <h2>2027년 1월 1일 확정 시행</h2>
          <p className="series-group-desc">
            법률 공포, 시행령 개정, 고시처럼 시행일이 확인된 항목만 모았습니다. 오른 요율과 달라지는 기준을 먼저
            보고, 근거 글에서 계산 예시까지 확인하십시오.
          </p>
          <div className={`we-scroll ${s.tableWrap}`}>
            <table className="post-table">
              <thead>
                <tr>
                  <th scope="col">항목</th>
                  <th scope="col">2027년 1월 1일부터</th>
                  <th scope="col">2026년과 비교</th>
                  <th scope="col">근거 글</th>
                </tr>
              </thead>
              <tbody>
                {CONFIRMED_ROWS.map((row) => (
                  <tr key={row.item}>
                    <td className={s.item}>{row.item}</td>
                    <td>{row.now}</td>
                    <td>{row.change}</td>
                    <td className={s.src}><Link href={row.href}>{row.label}</Link></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="note-inline">
            생산적금융 ISA는 법 시행일이 2027년 1월 1일로 확정됐고 계좌 출시일은 별도로 발표됩니다. 청년 IRP의
            청년 범위처럼 시행령으로 정할 내용은 아래 &lsquo;아직 확정되지 않은 것&rsquo;에서 확인하십시오.
          </p>
        </section>

        <section id="topics" className="series-group">
          <h2>여섯 주제로 찾아보기</h2>
          <p className="series-group-desc">
            세금·연말정산, 4대보험·급여, 연금, 복지·지원금, 주택·부동산, 금융·저축 여섯 주제로 나눴습니다. 카드의
            제목과 요약은 머니통 글 목록 데이터에서 그대로 가져왔고, 제목을 누르면 해당 글로 이동합니다.
          </p>
          <p className={s.topicLinks}>
            {TOPIC_GROUPS.map((group) => (
              <Link key={group.id} href={`#topic-${group.id}`}>{group.title}</Link>
            ))}
          </p>
        </section>

        {TOPIC_GROUPS.map((group) => {
          const posts = group.slugs.map((slug) => POST_BY_SLUG.get(slug)).filter(Boolean);
          return (
            <section key={group.id} id={`topic-${group.id}`} className="series-group">
              <h2>{group.title}</h2>
              <p className="series-group-desc">{group.desc}</p>
              <div className="blog-post-grid">
                {posts.map((post) => (
                  <Link key={post.slug} href={`/blog/${post.slug}`} className="blog-post-card series-card">
                    <div className="series-card-top">
                      <span className="series-card-date">{POST_DATES[post.slug] || ''}</span>
                    </div>
                    <h3>{post.title}</h3>
                    <p className="blog-post-card-desc">{post.desc}</p>
                    <div className="blog-post-card-meta">
                      <span>{post.calc ? '계산기' : '가이드'}</span>
                      <span>읽어보기</span>
                    </div>
                  </Link>
                ))}
              </div>
            </section>
          );
        })}

        <section id="calendar" className="series-group">
          <h2>2027년 월별 일정</h2>
          <p className="series-group-desc">
            각 근거 글에서 날짜를 확인한 일정만 적었습니다. 2027년 7월 국민연금 기준소득월액처럼 아직 고시되지
            않은 값은 &lsquo;고시 전&rsquo;으로 표시했습니다.
          </p>
          <div className={`we-scroll ${s.tableWrap}`}>
            <table className="post-table">
              <thead>
                <tr>
                  <th scope="col">시기</th>
                  <th scope="col">일정</th>
                  <th scope="col">근거 글</th>
                </tr>
              </thead>
              <tbody>
                {SCHEDULE_ROWS.map((row) => (
                  <tr key={`${row.when}-${row.what}`}>
                    <td className={s.when}>{row.when}</td>
                    <td>
                      {row.what}
                      {row.note && <span className={s.sub}>{row.note}</span>}
                    </td>
                    <td className={s.src}><Link href={row.href}>{row.label}</Link></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        <section id="pending" className="series-group">
          <h2>아직 확정되지 않은 것</h2>
          <p className="series-group-desc">
            2026년 12월 30일 기준으로 표결, 공포, 고시, 발표가 끝나지 않은 안건입니다. 확정된 것처럼 쓰지 않고
            상태를 그대로 적었습니다.
          </p>
          <div className="callout">
            <div>
              <strong>기준일 2026년 12월 30일, 아래 항목은 확정 전입니다</strong>
              <ul className={s.pendingList}>
                {PENDING_ITEMS.map((item) => (
                  <li key={item.title}>
                    <span className={`${g.badge} ${g.badgePlan}`}>{item.status}</span>{' '}
                    <strong>{item.title}</strong>: {item.body} <SourceLinks sources={item.sources} />
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>

        <section id="calculators" className="series-group">
          <h2>계산기와 구독</h2>
          <p className="series-group-desc">
            숫자를 내 경우로 바꿔 보려면 계산기를, 제도 전체를 다시 보려면 근거 글을 여십시오.
          </p>
          <div className="rel-cards">
            {CALCULATORS.map((item) => (
              <Link key={item.href} href={item.href} className="rel-card">
                <strong className="rel-card-title">{item.title}</strong>
                <span className="rel-card-why">{item.why}</span>
              </Link>
            ))}
          </div>
          <Link className="series-hub-banner" href="/subscribe">
            <span className="series-hub-banner-kicker">업데이트 알림</span>
            <strong className="series-hub-banner-title">2027년 제도 변경이 확정되면 새 글과 정리로 알려드립니다</strong>
            <span className="series-hub-banner-sub">
              RSS 주소 한 줄, 이메일 알림 신청, 즐겨찾기 세 가지 방법을 안내합니다.
            </span>
            <span className="series-hub-banner-more">구독 방법 보기 →</span>
          </Link>
        </section>

        <section id="faq" className="faq-section">
          <h2>2027년 변경, 많이 묻는 7가지</h2>
          <dl className="faq-list">
            {FAQ.map((item) => (
              <div key={item.q} className="faq-item">
                <dt>{item.q}</dt>
                <dd>
                  {item.a} <span className={s.faqSrc}>근거: <SourceLinks sources={item.sources} /></span>
                </dd>
              </div>
            ))}
          </dl>
        </section>

        <p className="note-inline">
          이 페이지는 2026년 12월 30일 기준으로 정리했습니다. 표결, 공포, 고시로 내용이 바뀌면 해당 근거 글과 이
          페이지를 같은 기준일로 고칩니다.
        </p>
      </article>
    </>
  );
}
