import Link from 'next/link';
import { AUTHOR_LIST, authorPath, personSchema } from '../_data/authors';

export const metadata = {
  title: { absolute: '편집팀 소개: 작성·검수 명의와 절차 | 머니통' },
  description:
    '머니통 글을 쓰는 머니통 편집팀과 검수하는 머니통 검수 데스크, 공식 자료 확인부터 검증 스크립트·발행·정정까지의 절차와 연락처를 안내합니다.',
  alternates: { canonical: '/authors' },
  openGraph: {
    title: '편집팀 소개: 작성·검수 명의와 절차',
    description:
      '머니통의 작성·검수 명의, 공식 자료 확인·검증 스크립트·발행·정정 절차, 다루는 주제와 연락처를 안내합니다.',
    url: 'https://moneytong.com/authors',
    type: 'website',
    siteName: '머니통',
    locale: 'ko_KR',
  },
};

const breadcrumbSchema = {
  '@context': 'https://schema.org',
  '@type': 'BreadcrumbList',
  itemListElement: [
    { '@type': 'ListItem', position: 1, name: '홈', item: 'https://moneytong.com' },
    { '@type': 'ListItem', position: 2, name: '편집팀 소개', item: 'https://moneytong.com/authors' },
  ],
};

export default function AuthorsPage() {
  return (
    <div className="post trust-page">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      {AUTHOR_LIST.map((profile) => (
        <script
          key={profile.slug}
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(personSchema(profile)) }}
        />
      ))}
      <h1>편집팀 소개</h1>
      <p className="post-meta">최종 수정일: 2026-12-31</p>
      <p>
        머니통은 세금·4대보험·연금·주택금융·정부지원금 정보를 공식 자료와 대조해 정리하고, 무료 생활금융 계산기를
        제공합니다. 이 페이지는 머니통의 글을 어떤 명의로 쓰고 검수하는지, 발행 전 어떤 절차를 거치는지 밝히기
        위해 운영합니다.
      </p>

      <h3>작성과 검수를 나눠 기록합니다</h3>
      <p>
        머니통의 모든 글 상단에는 작성 명의, 검수 명의, 검수일이 표시되고, Article 스키마에도 작성자(author)와
        검수자(reviewedBy)를 따로 적습니다. 개인 실명 대신 팀 명의를 쓰며, 확인되지 않은 자격이나 경력은 적지
        않습니다. 머니통은 외부 전문가가 개별 글을 확인한 것으로 표시하지 않습니다.
      </p>
      <ul className="author-list">
        {AUTHOR_LIST.map((profile) => (
          <li key={profile.slug} className="author-card">
            <span className="author-role">{profile.role}</span>
            <strong className="author-name">
              <Link href={authorPath(profile)}>{profile.name}</Link>
            </strong>
            <p>{profile.summary}</p>
            <p className="author-more">
              <Link href={authorPath(profile)}>{profile.name} 소개 보기</Link>
            </p>
          </li>
        ))}
      </ul>

      <h3>집필·검수 절차</h3>
      <ol>
        <li>
          <strong>공식 자료 확인</strong> — 법령, 정부 부처 보도자료, 국세청·금융위원회·한국은행 등 공공기관
          원문을 확인하고 기준일을 기록합니다.
        </li>
        <li>
          <strong>검증 스크립트</strong> — 본문·표·계산 예시의 숫자를 검증 스크립트로 다시 계산해 공식과 금액이
          맞는지 확인합니다.
        </li>
        <li>
          <strong>발행</strong> — 작성·검수 명의와 검수일, 출처를 표시하고 확인된 사실과 추정·미확인을 구분해
          적습니다.
        </li>
        <li>
          <strong>정정</strong> — 오류 신고가 들어오면 공식 자료를 다시 확인해 고치고, 글 하단의 &lsquo;이 글을
          고친 기록&rsquo;에 날짜와 수정 내용을 남깁니다.
        </li>
      </ol>
      <p>
        세부 기준은 <a href="/editorial-policy">편집 원칙</a>에 정리했습니다.
      </p>

      <h3>다루는 주제</h3>
      <ul>
        <li>
          <strong>세금</strong>: 연말정산, 종합소득세, 부가가치세, 세금 일정과 공제 제도
        </li>
        <li>
          <strong>4대보험</strong>: 건강보험, 국민연금, 고용보험, 산재보험과 관련 보험료·급여
        </li>
        <li>
          <strong>연금</strong>: 국민연금, 기초연금, 퇴직연금·IRP·연금저축
        </li>
        <li>
          <strong>주택금융</strong>: 주택 구입·전세·재산세·취득세와 주택 관련 금융 제도
        </li>
        <li>
          <strong>정부지원금</strong>: 지원금·급여·감면 제도의 대상과 신청 절차
        </li>
        <li>
          <strong>생활금융 계산기</strong>: 급여·퇴직금·대출·예금·전기요금·해외결제 수수료 등
        </li>
      </ul>

      <h3>연락처</h3>
      <p>
        글 내용의 오류 신고, 정정 요청, 취재·제휴 문의는{' '}
        <a href="mailto:support@moneytong.com">support@moneytong.com</a>으로 보내 주세요. 처리 절차는{' '}
        <a href="/corrections">정정 안내</a>, 일반 문의는 <a href="/contact">문의 페이지</a>에 정리했습니다.
      </p>

      <h3>함께 보는 문서</h3>
      <p>
        편집 기준은 <a href="/editorial-policy">편집 원칙</a>, 수익 구조는{' '}
        <a href="/how-we-make-money">수익 구조 안내</a>, 운영 주체는 <a href="/about">머니통 소개</a>에서 확인할
        수 있습니다.
      </p>
    </div>
  );
}
