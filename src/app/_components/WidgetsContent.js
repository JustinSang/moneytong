import Link from 'next/link';
import { CALCULATORS } from '../_data/calculators';
import EmbedCodeBox from './EmbedCodeBox';
import Icon from './Icon';
import s from './growth.module.css';

const SITE = 'https://moneytong.com';
const UPDATED = '2026-12-24';

const FAQ = [
  {
    q: '위젯을 붙이는 데 비용이 드나요? 가입이 필요한가요?',
    a: '무료이고 가입도 필요 없습니다. iframe 코드를 HTML에 붙여 넣으면 바로 표시됩니다.',
  },
  {
    q: '방문자가 입력한 값은 어디로 가나요?',
    a: '입력값은 방문자 브라우저에서만 계산되고 머니통 서버로 보내지 않습니다. 위젯 화면에는 머니통이 직접 배치한 광고가 없습니다.',
  },
  {
    q: '코드를 고쳐서 내 계산기로 쓸 수 있나요?',
    a: '코드는 그대로 붙여 넣는 방식입니다. 계산 로직을 바꿔 다시 배포하거나 유료로 재판매하지 말아 주세요. 화면에는 원본 계산기로 가는 머니통 링크가 함께 표시됩니다.',
  },
  {
    q: '계산 결과를 상담이나 계약의 근거로 써도 되나요?',
    a: '아니요. 모든 계산기는 참고용이며 실제 세액·요금·조건과 다를 수 있습니다. 공식 기관이나 전문가 안내를 함께 확인하세요.',
  },
];

export default function WidgetsContent() {
  const breadcrumb = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: SITE },
      { '@type': 'ListItem', position: 2, name: '계산기 위젯', item: `${SITE}/widgets` },
    ],
  };
  const collection = {
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    '@id': `${SITE}/widgets#webpage`,
    url: `${SITE}/widgets`,
    name: '머니통 무료 계산기 위젯 — 블로그·카페에 붙이기',
    description:
      '연봉 실수령액·퇴직금·대출·이자·취득세·재산세·자동차세·전기요금·전력계약·전기차 충전·해외결제 수수료 계산기를 iframe 코드로 붙여 쓰는 방법.',
    inLanguage: 'ko-KR',
    dateModified: UPDATED,
    isPartOf: { '@type': 'WebSite', name: '머니통', url: SITE },
    mainEntity: {
      '@type': 'ItemList',
      numberOfItems: CALCULATORS.length,
      itemListElement: CALCULATORS.map((c, i) => ({
        '@type': 'ListItem',
        position: i + 1,
        name: `${c.name} 위젯`,
        url: `${SITE}/blog/${c.slug}`,
      })),
    },
  };
  const faqPage = {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: FAQ.map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };

  return (
    <main className={s.page}>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumb) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(collection) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqPage) }} />

      <span className={s.kicker}>무료 계산기 위젯 · {UPDATED} 기준</span>
      <h1 className={s.title}>블로그·카페에 머니통 계산기 붙이기</h1>
      <p className={s.lead}>
        HTML에 iframe 코드 한 줄을 붙여 넣으면 머니통 계산기 {CALCULATORS.length}개가 그대로 표시됩니다. 회원가입도
        비용도 필요 없고, 방문자가 입력한 값은 브라우저에서만 계산됩니다.
      </p>
      <p className={s.meta}>계산기 {CALCULATORS.length}개 · 기준일 {UPDATED} · 무료</p>

      <div className={s.note}>
        <strong>이렇게 붙이면 됩니다</strong>
        <ol className={s.steps}>
          <li>아래에서 붙이고 싶은 계산기를 찾습니다.</li>
          <li>“이 계산기를 다른 곳에 붙여 넣기”를 눌러 코드를 복사한 뒤, 글 편집기의 HTML 영역에 붙여 넣습니다.</li>
          <li>코드에 높이를 자동으로 맞추는 스크립트가 들어 있어 계산기를 펼쳐도 잘리지 않습니다.</li>
        </ol>
        <p className={s.small}>
          출처 링크(원본 계산기: 머니통)는 유지해 주세요. 계산 결과는 참고용이며, 세법·요금제가 바뀌면 내용이
          달라질 수 있습니다.
        </p>
      </div>

      <h2 className={s.h2}>붙일 수 있는 계산기 {CALCULATORS.length}개</h2>
      <div className={s.cards}>
        {CALCULATORS.map((c) => (
          <section key={c.slug} className={s.card} aria-label={`${c.name} 위젯`}>
            <div className={s.cardTop}>
              <span className={s.cardIcon} aria-hidden><Icon name={c.icon || 'calculator'} /></span>
              <h3 className={s.cardTitle}>{c.name}</h3>
              {c.tag && <span className={s.cardTag}>{c.tag}</span>}
            </div>
            <p className={s.p}>{c.desc}</p>
            <div className={s.actions}>
              <Link className={s.btn} href={`/blog/${c.slug}`}>
                계산기 글 보기
              </Link>
              <a className={s.btn} href={`/embed/${c.slug}`}>
                위젯 화면 미리보기
              </a>
            </div>
            <EmbedCodeBox slug={c.slug} />
          </section>
        ))}
      </div>

      <h2 className={s.h2}>자주 묻는 질문</h2>
      <div className={s.faq}>
        {FAQ.map((f) => (
          <div key={f.q} className={s.faqItem}>
            <p className={s.faqQ}>Q. {f.q}</p>
            <p className={s.faqA}>{f.a}</p>
          </div>
        ))}
      </div>

      <h2 className={s.h2}>함께 보면 좋은 페이지</h2>
      <div className={s.related}>
        <Link className={s.btn} href="/calculators">
          계산기 모음
        </Link>
        <Link className={s.btn} href="/calendar/2027">
          2027 세금·금융 달력
        </Link>
        <Link className={s.btn} href="/subscribe">
          새 글 받아보기
        </Link>
        <Link className={s.btn} href="/about">
          머니통 소개
        </Link>
      </div>
    </main>
  );
}
