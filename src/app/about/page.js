export const metadata = {
  title: { absolute: '머니통 소개: 일상 속 돈 정보와 생활금융 계산기 | 머니통' },
  description:
    '머니통이 다루는 세금·4대보험·연금·주택금융·생활금융 정보와 계산기, 운영 주체 유니블솔루션, 공식 출처 우선 원칙을 안내합니다.',
  alternates: { canonical: '/about' },
  openGraph: {
    title: '머니통 소개: 일상 속 돈 정보와 생활금융 계산기',
    description:
      '정부지원금·환급금·보험·세금·연금·주택금융 정보와 생활금융 계산기를 제공하는 머니통의 운영 주체 유니블솔루션과 운영 원칙을 안내합니다.',
    url: 'https://moneytong.com/about',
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
    { '@type': 'ListItem', position: 2, name: '머니통 소개', item: 'https://moneytong.com/about' },
  ],
};

export default function AboutPage() {
  return (
    <div className="post trust-page">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <h1>머니통 소개</h1>
      <p className="post-meta">최종 수정일: 2026-12-24</p>
      <p>
        머니통은 정부지원금, 환급금, 보험, 세금, 연금, 주택금융처럼 일상에서 자주 마주치는 돈 정보를 알기 쉽게
        정리하고, 직접 계산해 볼 수 있는 생활금융 계산기를 제공하는 웹사이트입니다.
      </p>
      <p>
        복잡한 제도와 숫자를 한 화면에서 이해할 수 있도록 공식 자료를 바탕으로 글을 쓰고, 계산기는 입력한 값을
        브라우저에서만 계산합니다. 사이트는 회원가입과 로그인 없이 이용할 수 있습니다.
      </p>

      <h3>운영 주체와 문의</h3>
      <p>
        머니통은 유니블솔루션이 운영합니다. 서비스 이용, 기사 내용의 오류 신고와 정정 요청, 개인정보 관련 문의는{' '}
        <a href="mailto:support@moneytong.com">support@moneytong.com</a>으로 보내 주세요. 접수된 내용은 확인 후
        답변드립니다.
      </p>
      <p>
        개인정보 처리에 관한 내용은 <a href="/privacy">개인정보처리방침</a>, 사이트 이용에 관한 안내는{' '}
        <a href="/terms">이용약관</a>, 서비스 소개와 문의 안내는 <a href="/contact">문의 페이지</a>에서 확인할 수
        있습니다.
      </p>

      <h3>콘텐츠 범위</h3>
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
          <strong>생활금융 계산기</strong>: 급여·퇴직금·대출·예금·전기요금·해외결제 수수료 등
        </li>
      </ul>

      <h3>운영 원칙</h3>
      <ul>
        <li>
          <strong>공식 출처 우선</strong>: 법령, 정부 부처 보도자료, 국세청·금융위원회·한국은행 등 공공기관 자료를
          먼저 확인하고 본문에 출처를 연결합니다.
        </li>
        <li>
          <strong>참고용 안내</strong>: 글과 계산 결과는 일반적인 참고 정보이며, 개인의 실제 세액·보험료·지급액을
          확정하지 않습니다. 중요한 결정 전에는 공공기관의 최신 안내를 확인해 주세요.
        </li>
        <li>
          <strong>수익 보장 표현 금지</strong>: 투자·예금·연금 상품의 수익을 보장하지 않으며, 특정 상품 가입을
          권유하지 않습니다.
        </li>
        <li>
          <strong>광고·제휴 표시</strong>: 사이트에는 Google AdSense 광고가 표시될 수 있으며, 광고 수익은 사이트
          운영에 사용됩니다. 제휴·협찬 콘텐츠가 있으면 본문에 표시하고, 광고 여부가 콘텐츠의 결론을 바꾸지
          않습니다.
        </li>
      </ul>
      <p>
        글의 작성·검증·정정 기준은 <a href="/editorial-policy">편집 원칙</a>, 실제 정정 사례와 신고 방법은{' '}
        <a href="/corrections">정정 안내</a>, 글을 쓰고 검수하는 명의는 <a href="/authors">편집팀 소개</a>에서
        확인할 수 있습니다.
      </p>
    </div>
  );
}
