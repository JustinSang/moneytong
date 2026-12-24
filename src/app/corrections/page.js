export const metadata = {
  title: { absolute: '정정 안내 — 오류 신고와 수정 기록 | 머니통' },
  description:
    '머니통의 오류 신고 방법, 확인·수정 절차, 글 하단 수정 기록 표기 방식과 실제로 확인된 정정 사례를 안내합니다.',
  alternates: { canonical: '/corrections' },
  openGraph: {
    title: '정정 안내 — 오류 신고와 수정 기록',
    description:
      '머니통의 오류 신고 방법과 처리 절차, 수정 기록 표기 방식, 공개된 정정 사례를 안내합니다.',
    url: 'https://moneytong.com/corrections',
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
    { '@type': 'ListItem', position: 2, name: '정정 안내', item: 'https://moneytong.com/corrections' },
  ],
};

export default function CorrectionsPage() {
  return (
    <div className="post trust-page">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <h1>정정 안내</h1>
      <p className="post-meta">최종 수정일: 2026-12-24</p>
      <p>
        머니통은 글의 오류를 발견하면 공식 자료를 다시 확인하고, 확인된 오류는 본문과 수정 기록에 반영합니다. 아래는
        오류 신고 방법과 처리 절차, 수정 기록 표기 방식, 실제로 공개된 정정 사례입니다.
      </p>

      <h3>오류 신고 방법</h3>
      <p>
        오류가 의심되는 부분을 발견하면 <a href="mailto:support@moneytong.com">support@moneytong.com</a>으로 알려
        주세요. 확인을 위해 다음 내용을 함께 보내 주시면 처리에 도움이 됩니다.
      </p>
      <ul>
        <li>글 제목과 페이지 주소(URL)</li>
        <li>잘못된 부분과 현재 표시된 내용</li>
        <li>확인할 수 있는 공식 자료나 근거</li>
      </ul>
      <p>
        주민등록번호, 계좌번호, 비밀번호처럼 민감한 개인정보는 이메일에 포함하지 않는 편이 안전합니다.
      </p>

      <h3>처리 절차</h3>
      <ol>
        <li>접수한 내용의 페이지와 해당 부분을 확인합니다.</li>
        <li>법령·공공기관 안내 등 공식 자료와 대조해 오류 여부를 확인합니다.</li>
        <li>오류가 확인되면 본문을 고치고, 수정한 날짜와 내용을 수정 기록에 남깁니다.</li>
        <li>수정 결과와 근거를 확인한 뒤 답변드립니다.</li>
      </ol>

      <h3>수정 기록 표기 방식</h3>
      <p>
        각 글 하단의 &lsquo;이 글을 고친 기록&rsquo; 접이식 영역에 수정 날짜와 바뀐 내용을 &lsquo;날짜 — 내용&rsquo;
        형식으로 남깁니다. 글의 기준일과 공식 출처는 하단의 안내·출처 고지에 표시하며, 수정 기록에는 무엇을 왜
        바꿨는지 함께 적습니다.
      </p>

      <h3>공개된 정정 사례</h3>
      <p>
        실제 수정 기록에 남은 내용 중 확인된 사례입니다. 날짜를 눌러 해당 글의 수정 기록을 확인할 수 있습니다.
      </p>
      <ul className="correction-cases">
        <li>
          <a href="/blog/car-tax-calculator">
            <strong>2026-12-24 · 자동차세 계산기</strong>
          </a>
          <span>
            2,000cc 5년차·12년차 세액을 검산하고, 연납 공제 기준을 지방교육세 포함 연세액으로 바로잡았습니다.
          </span>
        </li>
        <li>
          <a href="/blog/contract-power-calculator">
            <strong>2026-12-23 · 상가 계약전력 안내</strong>
          </a>
          <span>
            계약전력과 월 사용량을 혼동한 450kWh/kW·월 산식을 쓰지 않도록 안내 문구를 바로잡았습니다.
          </span>
        </li>
        <li>
          <a href="/blog/salary-calculator">
            <strong>2026-12-24 · 연봉 실수령액 계산기</strong>
          </a>
          <span>
            국민연금 상한 659만 원의 적용 기간을 2026년 7월~2027년 6월로 바로잡고, 2027년 7월 기준소득월액 변경 글을
            연결했습니다.
          </span>
        </li>
      </ul>
      <p>
        정정 요청: <a href="mailto:support@moneytong.com">support@moneytong.com</a> · 편집 기준:{' '}
        <a href="/editorial-policy">편집 원칙</a> · 운영 주체: <a href="/about">머니통 소개</a>
      </p>
    </div>
  );
}
