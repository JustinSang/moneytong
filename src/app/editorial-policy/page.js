export const metadata = {
  title: { absolute: '편집 원칙: 공식 출처·검증·정정 안내 | 머니통' },
  description:
    '머니통이 공식 출처 확인, 사실·추정 구분, 계산 예시 검증, AI 보조와 발행 검증, 정정 절차, 광고 표시를 운영하는 기준을 안내합니다.',
  alternates: { canonical: '/editorial-policy' },
  openGraph: {
    title: '편집 원칙: 공식 출처·검증·정정 안내',
    description:
      '공식 출처 확인부터 계산 예시 검산, 정정 기록, 광고·제휴 표시까지 머니통의 편집 기준을 안내합니다.',
    url: 'https://moneytong.com/editorial-policy',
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
    { '@type': 'ListItem', position: 2, name: '편집 원칙', item: 'https://moneytong.com/editorial-policy' },
  ],
};

export default function EditorialPolicyPage() {
  return (
    <div className="post trust-page">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <h1>편집 원칙</h1>
      <p className="post-meta">최종 수정일: 2026-12-24</p>
      <p>
        머니통은 세금·4대보험·연금·주택금융·생활금융 정보를 공식 자료와 대조해 전달합니다. 이 페이지는 글을 쓰고,
        숫자를 검산하고, 오류를 고치는 기준을 정리한 편집 정책입니다.
      </p>

      <h3>1. 공식 출처를 직접 확인하고 본문에 연결합니다</h3>
      <p>
        법령, 정부 부처 보도자료, 국세청·금융위원회·한국은행 등 공공기관의 원문을 확인한 뒤 글을 씁니다. 본문과
        글 하단의 출처 안내에 확인한 자료를 연결하고, 기준일과 확인 시점을 함께 적습니다.
      </p>

      <h3>2. 확인된 사실과 추정·미확인을 구분합니다</h3>
      <p>
        확정된 사실과 추정·판단, 발표 전 제도나 아직 확인되지 않은 수치를 문장과 표에서 나눠 표시합니다. 확정되지
        않은 숫자나 일정은 확정된 것처럼 쓰지 않습니다.
      </p>

      <h3>3. 계산 예시는 가정임을 밝히고 다시 검산합니다</h3>
      <p>
        계산 예시는 모두 가정임을 명시하고, 발행 전 검증 스크립트로 같은 공식과 숫자를 다시 계산해 본문의 금액과
        일치하는지 확인합니다. 실제 세액·보험료·지급액은 개인별 조건과 적용 시점에 따라 달라질 수 있습니다.
      </p>

      <h3>4. AI 보조 초안을 공식 자료와 검증 절차로 확인합니다</h3>
      <p>
        초안은 AI 보조로 작성할 수 있습니다. 다만 공식 자료 대조와 검증 스크립트를 거친 뒤 발행하며, 외부 전문가가
        개별 글을 확인한 것으로 표시하지 않습니다. 제목·설명·표·수치가 서로 맞는지도 발행 전에 확인합니다.
      </p>

      <h3>5. 오류가 확인되면 정정하고 수정 기록을 남깁니다</h3>
      <p>
        오류를 발견하면 공식 자료를 다시 확인한 뒤 본문을 고치고, 글 하단의 &lsquo;이 글을 고친 기록&rsquo;에 날짜와
        수정 내용을 남깁니다. 정정 요청은{' '}
        <a href="mailto:support@moneytong.com">support@moneytong.com</a>으로 받습니다. 처리 절차와 공개된 정정 사례는{' '}
        <a href="/corrections">정정 안내</a>에 정리합니다.
      </p>

      <h3>6. 광고·제휴가 있으면 본문에 표시합니다</h3>
      <p>
        사이트에는 Google AdSense 광고가 표시될 수 있습니다. 제휴·협찬 콘텐츠가 있으면 본문에 표시하며, 광고·제휴
        여부가 콘텐츠의 선택과 결론에 영향을 주지 않습니다.
      </p>

      <h3>7. 정보 제공이며 수익을 보장하지 않습니다</h3>
      <p>
        머니통의 글과 계산기는 일반적인 정보 제공을 목적으로 하며, 투자·세무 자문이 아닙니다. 특정 상품의 수익을
        보장하지 않으며, 중요한 결정 전에는 공공기관·금융회사나 해당 분야 전문가의 최신 안내를 확인해 주세요.
      </p>
      <p>
        운영 주체와 콘텐츠 범위는 <a href="/about">머니통 소개</a>, 문의 처는 <a href="/contact">문의 페이지</a>에서
        확인할 수 있습니다. 글을 쓰고 검수하는 명의와 절차는 <a href="/authors">편집팀 소개</a>에 정리했습니다.
      </p>
    </div>
  );
}
