import Link from 'next/link';
import { ALL_POSTS } from '../_data/site';
import { POST_DATES } from '../_data/series';
import CopyField from './CopyField';
import Icon from './Icon';
import s from './growth.module.css';

const SITE = 'https://moneytong.com';
const RSS_URL = `${SITE}/rss.xml`;
const EMAIL = 'support@moneytong.com';
const UPDATED = '2026-12-24';

const MAIL_SUBJECT = '머니통 새 글 알림 신청';
const MAIL_BODY = [
  '머니통 새 글 알림을 신청합니다.',
  '새 글이 올라올 때 이 주소로 알려주세요.',
  '',
  '(선택) 관심 분야: 세금·연말정산 / 건강보험 / 연금·복지 / 주택·청약',
].join('\n');
const MAILTO = `mailto:${EMAIL}?subject=${encodeURIComponent(MAIL_SUBJECT)}&body=${encodeURIComponent(MAIL_BODY)}`;

const FAQ = [
  {
    q: '이메일 주소를 입력하는 구독 폼은 왜 없나요?',
    a: '머니통은 서버 없이 정적 파일로 운영되는 사이트라 이메일 주소를 안전하게 보관하고 자동으로 발송할 시스템이 아직 없습니다. 받을 수 없는 메일을 약속하는 입력란을 두는 대신, RSS와 이메일 알림 신청 메일로 안내합니다.',
  },
  {
    q: 'RSS가 뭔가요? 어렵지 않나요?',
    a: 'RSS는 새 글이 올라올 때 제목·요약·링크를 리더 앱으로 보내주는 표준 방식입니다. Feedly, Inoreader 같은 무료 리더 앱이나 브라우저 확장 프로그램에 주소 한 줄을 넣으면 되고, 이메일 주소를 내지 않아도 됩니다.',
  },
  {
    q: '새 글은 얼마나 자주 올라오나요?',
    a: '정해진 주기는 없습니다. 세금 일정이나 제도 변경처럼 시의성 있는 주제가 생기면 여러 편을 연달아 올리고, 그렇지 않으면 조용한 주도 있습니다.',
  },
  {
    q: '이메일 알림은 언제쯤 자동으로 바뀌나요?',
    a: '아직 일정을 정하지 않았습니다. 자동 발송 수단이 준비되면 이 페이지와 RSS로 먼저 알리고, 신청해 주신 주소로도 안내드립니다.',
  },
  {
    q: '카카오톡 알림이나 네이버 구독은 없나요?',
    a: '없습니다. 운영하지 않는 채널을 안내하지 않기 위해 이 페이지에는 실제로 받아볼 수 있는 방법만 적었습니다.',
  },
];

function recentPosts(limit) {
  return [...ALL_POSTS]
    .sort((a, b) => (POST_DATES[b.slug] || '').localeCompare(POST_DATES[a.slug] || ''))
    .slice(0, limit);
}

export default function SubscribeContent() {
  const posts = recentPosts(6);

  const breadcrumb = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: SITE },
      { '@type': 'ListItem', position: 2, name: '새 글 받아보기', item: `${SITE}/subscribe` },
    ],
  };
  const webPage = {
    '@context': 'https://schema.org',
    '@type': 'WebPage',
    '@id': `${SITE}/subscribe#webpage`,
    url: `${SITE}/subscribe`,
    name: '머니통 새 글 받아보는 방법: RSS·이메일 알림·즐겨찾기',
    description:
      '머니통 새 글을 받아보는 세 가지 방법. RSS 주소, 이메일 알림 신청 메일, 즐겨찾기와 인쇄용 체크리스트를 안내합니다.',
    inLanguage: 'ko-KR',
    dateModified: UPDATED,
    isPartOf: { '@type': 'WebSite', name: '머니통', url: SITE },
    publisher: { '@type': 'Organization', name: '머니통', url: SITE },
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
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(webPage) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqPage) }} />

      <span className={s.kicker}>새 글 받아보기 · {UPDATED} 기준</span>
      <h1 className={s.title}>머니통 새 글, 어떻게 받아볼까요</h1>
      <p className={s.lead}>
        머니통은 회원가입도, 이메일 주소를 적는 구독 입력란도 두지 않습니다. 대신 지금 바로 쓸 수 있는 세 가지
        방법을 안내합니다. 이메일 알림은 자동 발송 시스템이 준비되기 전까지 신청 메일을 받아 운영자가 직접
        보내드립니다.
      </p>
      <p className={s.meta}>최종 수정일 {UPDATED}, 운영 유니블솔루션, 문의 {EMAIL}</p>

      <div className={s.cards}>
        <section className={s.card} aria-label="RSS로 받아보기">
          <div className={s.cardTop}>
            <span className={s.cardIcon} aria-hidden><Icon name="rss" /></span>
            <h2 className={s.cardTitle}>1. RSS: 지금 바로, 자동으로</h2>
            <span className={s.cardTag}>추천</span>
          </div>
          <p className={s.p}>
            새 글이 올라오면 리더 앱에 제목·요약·링크가 자동으로 표시됩니다. 이메일 주소를 내지 않아도 되고,
            원할 때 리더에서 빼면 그만입니다.
          </p>
          <code className={s.code}>{RSS_URL}</code>
          <div className={s.actions}>
            <CopyField value={RSS_URL} label="RSS 주소 복사" className={s.btn} />
            <a className={s.btn} href="/rss.xml">
              RSS 파일 열어보기
            </a>
          </div>
          <ol className={s.steps}>
            <li>Feedly·Inoreader 같은 무료 RSS 리더 앱(또는 브라우저 확장 프로그램)을 엽니다.</li>
            <li>“피드 추가”에 위 주소를 붙여넣습니다.</li>
            <li>머니통 새 글이 리더 목록에 쌓입니다. 읽고 싶은 것만 열어보면 됩니다.</li>
          </ol>
          <p className={s.small}>RSS 파일에는 최신 글의 제목·요약·링크가 담겨 있고, 새 글을 발행하면 자동으로 갱신됩니다.</p>
        </section>

        <section className={s.card} aria-label="이메일 알림 신청">
          <div className={s.cardTop}>
            <span className={s.cardIcon} aria-hidden><Icon name="mail" /></span>
            <h2 className={s.cardTitle}>2. 이메일 알림: 신청 메일로</h2>
            <span className={s.cardTag}>자동 발송 전</span>
          </div>
          <p className={s.p}>
            아직 이메일 뉴스레터를 자동으로 보내는 시스템이 없습니다. 아래 버튼으로 알림 신청 메일을 보내주시면,
            운영자가 확인한 뒤 새 글이 올라올 때 <strong>{EMAIL}</strong>에서 직접 안내 메일을 보내드립니다.
          </p>
          <div className={s.actions}>
            <a className={`${s.btn} ${s.btnPrimary}`} href={MAILTO}>
              이메일 알림 신청 메일 보내기
            </a>
          </div>
          <ol className={s.steps}>
            <li>버튼을 누르면 메일 앱에 받는 사람({EMAIL})과 제목·본문이 채워집니다.</li>
            <li>그대로 보내주세요. 관심 분야를 한 줄 적어주시면 참고하겠습니다.</li>
            <li>새 글이 올라올 때만 보내드립니다. 자동 발송이 아니라 사람이 직접 보내므로 늦어질 수 있습니다.</li>
          </ol>
          <p className={s.small}>
            메일 앱이 열리지 않으면 {EMAIL}로 제목에 “머니통 새 글 알림 신청”이라고 적어 보내주세요. 받기 중단은 같은
            주소로 “중단”이라고 답장하면 됩니다. 주소는 알림 용도로만 쓰고 다른 곳에 넘기지 않습니다.
          </p>
        </section>

        <section className={s.card} aria-label="즐겨찾기와 인쇄물">
          <div className={s.cardTop}>
            <span className={s.cardIcon} aria-hidden><Icon name="star" /></span>
            <h2 className={s.cardTitle}>3. 즐겨찾기·인쇄물: 계정 필요 없음</h2>
          </div>
          <p className={s.p}>
            자주 찾는 페이지는 브라우저 즐겨찾기에 넣어 두면 빠릅니다. 키보드에서 <strong>Ctrl + D</strong>(Mac은{' '}
            <strong>Cmd + D</strong>)를 누르고 이름을 저장하세요. 출력해서 책상에 붙여 두는 자료도 있습니다.
          </p>
          <div className={s.actions}>
            <a className={s.btn} href="/downloads/2028-january-paycheck-checklist.pdf" download>
              2028년 1월 체크리스트 PDF
            </a>
            <Link className={s.btn} href="/calendar/2027">
              2027년 세금 달력
            </Link>
            <Link className={s.btn} href="/checklists/2027-h2">
              2027 하반기 체크리스트
            </Link>
          </div>
        </section>
      </div>

      <h2 className={s.h2}>최근에 올라온 글</h2>
      <ul className={s.list}>
        {posts.map((p) => (
          <li key={p.slug} className={s.listItem}>
            <Link className={s.listTitle} href={`/blog/${p.slug}`}>
              {p.title}
            </Link>
            <p className={s.listDesc}>{p.desc}</p>
          </li>
        ))}
      </ul>
      <div className={s.related}>
        <Link className={s.btn} href="/blog">
          전체 글 목록 보기
        </Link>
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
          계산기 11개 모음
        </Link>
        <Link className={s.btn} href="/calendar/2027">
          2027 세금·금융 달력
        </Link>
        <Link className={s.btn} href="/widgets">
          계산기 위젯 붙이기
        </Link>
        <Link className={s.btn} href="/about">
          소개
        </Link>
        <Link className={s.btn} href="/privacy">
          개인정보처리방침
        </Link>
      </div>
    </main>
  );
}
