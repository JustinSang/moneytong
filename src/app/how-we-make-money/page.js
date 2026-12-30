export const metadata = {
  title: { absolute: '수익 구조 안내: 광고·제휴와 편집의 분리 | 머니통' },
  description:
    '머니통이 수익을 얻는 방법과 광고가 편집에 개입하지 않는 원칙, 제휴 링크 표기 방식, 오류 정정 절차를 안내합니다.',
  alternates: { canonical: '/how-we-make-money' },
  openGraph: {
    title: '수익 구조 안내: 광고·제휴와 편집의 분리',
    description:
      '머니통의 현재 수익원(디스플레이 광고), 광고와 편집의 분리 원칙, 제휴 링크 표기 방식, 정정 절차를 안내합니다.',
    url: 'https://moneytong.com/how-we-make-money',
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
    { '@type': 'ListItem', position: 2, name: '수익 구조 안내', item: 'https://moneytong.com/how-we-make-money' },
  ],
};

export default function HowWeMakeMoneyPage() {
  return (
    <div className="post trust-page">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <h1>수익 구조 안내</h1>
      <p className="post-meta">최종 수정일: 2026-12-30</p>
      <p>
        머니통은 세금·4대보험·연금·주택금융·정부지원금 정보를 공식 자료로 정리하고 무료 계산기를 제공합니다. 이
        페이지는 머니통이 어떻게 수익을 얻고, 그 수익이 글과 계산기에 어떤 영향을 주지 않는지 밝히기 위해
        운영합니다.
      </p>

      <h3>1. 현재 수익원은 디스플레이 광고가 전부입니다</h3>
      <p>
        머니통은 현재 Google AdSense를 통한 디스플레이 광고 외에 다른 수익원이 없습니다. 유료 회원제, 유료
        리포트, 제휴 링크, 협찬 콘텐츠는 운영하지 않습니다. 사이트의 모든 글과 계산기는 무료로 볼 수 있습니다.
      </p>
      <p>
        광고 게재가 승인되면 글 본문의 정해진 위치에 광고가 표시될 수 있고, 광고가 표시되는 영역에는
        &lsquo;광고&rsquo;라고 표기합니다. 광고 게재 여부와 관계없이 글의 결론과 계산 결과는 같습니다.
      </p>

      <h3>2. 광고와 편집은 분리되어 있습니다</h3>
      <p>
        광고 위치는 글의 길이와 읽기 흐름을 기준으로 정하고, 특정 광고주나 상품을 위해 배치하지 않습니다. 광고주가
        글의 주제, 내용, 결론에 관여하지 않으며, 광고 수익을 이유로 특정 상품을 추천하거나 결론을 바꾸지 않습니다.
      </p>
      <p>
        계산기의 입력칸, 버튼, 결과 숫자 근처에는 광고를 배치하지 않습니다. 계산 결과를 확인하는 과정에서 광고를
        잘못 누르도록 유도하는 배치도 하지 않습니다.
      </p>

      <h3>3. 제휴 링크는 현재 없으며, 도입하면 표기합니다</h3>
      <p>
        머니통은 현재 제휴 링크나 대가를 받은 링크를 사용하지 않습니다. 외부 링크는 법령, 정부 부처, 공공기관의
        원문으로 연결하는 용도입니다.
      </p>
      <p>
        향후 제휴나 대가 관계가 있는 링크를 도입하면, 해당 링크가 있는 글의 본문과 링크 주변에 대가 관계를
        표시하고, 제휴 여부가 글의 선택과 결론에 영향을 주지 않는다는 원칙을 그대로 유지합니다. 제휴 상품의
        수익이나 조건을 보장하지 않습니다.
      </p>

      <h3>4. 오류가 있으면 정정하고 기록합니다</h3>
      <p>
        글과 계산기의 오류는 공식 자료를 다시 확인한 뒤 고치고, 글 하단의 &lsquo;이 글을 고친 기록&rsquo;에 날짜와
        수정 내용을 남깁니다. 오류 신고 방법과 처리 절차, 공개된 정정 사례는{' '}
        <a href="/corrections">정정 안내</a>에서 확인할 수 있습니다. 신고는{' '}
        <a href="mailto:support@moneytong.com">support@moneytong.com</a>으로 받습니다.
      </p>

      <h3>5. 함께 확인할 수 있는 문서</h3>
      <p>
        운영 주체와 다루는 주제는 <a href="/about">머니통 소개</a>, 공식 출처 확인과 검증 절차는{' '}
        <a href="/editorial-policy">편집 원칙</a>, 글을 쓰고 검수하는 명의와 절차는{' '}
        <a href="/authors">편집팀 소개</a>, 개인정보 처리 기준은 <a href="/privacy">개인정보처리방침</a>에
        정리했습니다.
      </p>
    </div>
  );
}
