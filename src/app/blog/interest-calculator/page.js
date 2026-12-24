import GroundedArticle from '../../_components/GroundedArticle';

export const metadata = {
  title: '예금 이자 계산기 | 일반과세 단리와 월복리 세후 이자 추정',
  description:
    '예치 원금, 금리, 기간으로 일반과세 15.4%를 단순 적용한 세후 이자를 추정합니다. 비과세와 세금우대 계산은 제공하지 않습니다. 예금자보호 한도와 상품별 세제 요건은 공식 자료를 확인하세요.',
  openGraph: {
    title: '예금 이자 계산기: 일반과세 세후 이자 추정',
    description: '일반과세 15.4%를 단순 적용한 예금 이자 추정입니다. 비과세, 금융소득종합과세, 건강보험 판정은 별도 확인하세요.',
    url: 'https://moneytong.com/blog/interest-calculator',
    type: 'article',
    images: [
      {
        url: '/images/og-interest-calculator.png',
        width: 1200,
        height: 630,
        alt: '예금 이자 계산기, 세후 이자 계산',
      },
    ],
  },
};

const DEPOSIT_PROTECTION_URL = 'https://www.fsc.go.kr/edu/news/85077';
const TAX_EXEMPT_URL = 'https://www.law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=1000758054';
const COOP_DEPOSIT_URL = 'https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1027428825';
const COOP_LIMIT_URL = 'https://www.law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=1034806529';
const HEALTH_DEPENDENT_URL = 'https://www.law.go.kr/LSW/flDownload.do?flSeq=169566181&bylClsCd=110201';
const INTEREST_TAX_URL = 'https://law.go.kr/LSW/lsLinkCommonInfo.do?lsJoLnkSeq=1026637371';
const LOCAL_TAX_URL = 'https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1031061107';

const model = {
  title: '예금 이자 계산기: 일반과세 세후 이자와 만기 수령액 추정',
  postMeta: '2026-09-02 · 머니통',
  articleType: 'calculator',
  slug: 'interest-calculator',
  lastModified: '2026-12-24',
  faqHeading: '예금 이자와 세금, 가입 전에 묻는 4가지',
  heroImage: '/images/interest-calculator-hero.png',
  heroImageAlt: '저금통과 동전을 앞에 두고 이자를 확인하는 따뜻한 일러스트',
  hero: {
    tag: '정기예금과 이자소득세',
    big: '연 3.5% 예금 1,000만원,<br />1년 단리와 일반과세 가정 시 <em>세후 이자 약 29만 6,100원</em>',
    sub: '일반과세 15.4% 단순 차감, 단리 vs 월복리 추정, 비과세 계산은 미지원',
  },
  summary: {
    heading: '예금 이자 3초 요약',
    items: [
      '<b>세후 이자</b>: 일반과세 가정에서 <code>세전 이자 × 0.846</code>으로 단순 추정하며, 원금 포함 만기액은 원금 + 세후 이자입니다.',
      '<b>단리 vs 복리 격차</b>: 1년 만기 시 차이는 미미하지만, 3년 이상 장기 예치 시 복리의 이자 증액 효과가 급격히 확대됩니다.',
      '<b>세금과 건강보험</b>: 금융소득종합과세와 건강보험 피부양자 판정은 각자 다른 법령과 요건에 따릅니다. 이 계산기는 자격이나 보험료를 판정하지 않습니다.',
    ],
  },
  intro:
    '계산기는 예치 원금, 연이율, 개월 수에 대해 단리 또는 월복리를 산출한 뒤 일반과세 15.4%를 세전 이자에 한 번 적용하는 단순 추정입니다. 금융상품의 실제 이자지급과 원천징수 시점, 일수, 중도해지 조건은 반영하지 않으며 비과세와 세금우대 과세유형을 선택할 수 없습니다.\n\n예금자보호는 2025년 9월 1일부터 금융회사별 1억원 한도이며 보호 대상 원금과 이자를 합산합니다. 금융회사 유형별 보호 대상 상품 여부는 <a href="' + DEPOSIT_PROTECTION_URL + '" target="_blank" rel="noopener noreferrer">금융위원회 안내</a>를 확인하세요.',
  sections: [
    {
      h2: '내 예금 세후 수령액: 바로 계산해 보기',
      prose: '원금(만원 단위), 연이율(%), 예치 기간을 입력하고 단리 또는 월복리를 선택하세요.',
      visual: { type: 'interestCalc' },
    },
    {
      h2: '원금 1,000만 원, 12개월 단리 기준 일반과세 예시',
      prose: '단리, 12개월, 일반과세 15.4%를 가정한 산술 예시입니다. 비과세 자격이나 실제 금융상품 수익을 나타내지 않습니다.',
      visual: {
        type: 'table',
        head: ['약정 금리 (연)', '세전 이자', '원천징수(15.4%)', '세후 이자'],
        rows: [
          ['<strong>연 3.0%</strong>', '300,000원', '46,200원', '<strong>253,800원</strong>'],
          ['<strong>연 3.5%</strong>', '350,000원', '53,900원', '<strong>296,100원</strong>'],
          ['<strong>연 4.0%</strong>', '400,000원', '61,600원', '<strong>338,400원</strong>'],
          ['<strong>연 4.5%</strong>', '450,000원', '69,300원', '<strong>380,700원</strong>'],
        ],
      },
      note: '※ 15.4%는 소득세 14%와 지방소득세 1.4%를 합한 일반과세의 단순 계산 가정입니다. 비과세종합저축은 65세 이상이라는 이유만으로 가입되는 것이 아니며 법정 대상, 한도, 제한을 별도로 확인해야 합니다. ISA 비과세도 이 계산기의 일반과세와 다른 제도이므로, 2027년 1월 1일 시행되는 생산적금융 ISA의 조건은 <a href="/blog/2027-productive-finance-isa">생산적금융 ISA 가입 전 6가지</a>에서 확인하세요. 이자소득 비과세가 적용되는 청년 자산형성 상품은 <a href="/blog/2027-youth-future-savings-3rd">2027년 청년미래적금 3차 모집과 기여금 15%, 25%</a>에서 확인할 수 있습니다. <a href="' + INTEREST_TAX_URL + '" target="_blank" rel="noopener noreferrer">소득세법 제129조</a> · <a href="' + LOCAL_TAX_URL + '" target="_blank" rel="noopener noreferrer">지방세법 제103조의13</a> · <a href="' + TAX_EXEMPT_URL + '" target="_blank" rel="noopener noreferrer">조세특례제한법 제88조의2</a>',
    },
    {
      h2: '예금 보호, 세제, 건강보험 판정은 각각 별도 확인',
      prose: '계산기 결과만으로 예금 보호 범위, 비과세 자격, 금융소득종합과세나 피부양자 자격을 판단할 수 없습니다.',
      visual: {
        type: 'callout',
        tone: 'warn',
        icon: '⚠️',
        body: '<b>예금자보호</b><br />• 2025년 9월 1일부터 보호한도는 금융회사별 1억원이며, 보호 대상 원금과 이자를 합산합니다. 모든 금융상품이 보호되는 것은 아닙니다. <a href="' + DEPOSIT_PROTECTION_URL + '" target="_blank" rel="noopener noreferrer">금융위원회 안내</a><br /><br /><b>세금과 건강보험</b><br />• 금융소득종합과세와 건강보험 피부양자 자격은 서로 다른 제도입니다. 피부양자는 소득 합계·재산 및 관계 등 현행 요건을 함께 심사하므로 특정 이자액만으로 즉시 자격 상실이나 보험료를 단정할 수 없습니다. <a href="' + HEALTH_DEPENDENT_URL + '" target="_blank" rel="noopener noreferrer">건강보험 시행규칙 별표 1의2</a>를 확인하세요.<br /><br /><b>비과세·상호금융 예탁금</b><br />• 비과세종합저축은 연령만으로 가입 자격이 생기지 않으며 법정 대상·한도·최근 금융소득종합과세 이력 제한 등이 적용됩니다. 상호금융 예탁금도 가입연도와 대상에 따라 달라져, 일반적으로 2026 신규 가입분 5%, 2027년 이후 신규 가입분 9% 과세 규정이 있습니다. 계산기에는 이 제도를 반영하지 않습니다. <a href="' + TAX_EXEMPT_URL + '" target="_blank" rel="noopener noreferrer">비과세종합저축 법령</a> · <a href="' + COOP_DEPOSIT_URL + '" target="_blank" rel="noopener noreferrer">조합등예탁금 법령</a> · <a href="' + COOP_LIMIT_URL + '" target="_blank" rel="noopener noreferrer">가입 제한</a>',
      },
    },
    {
      h2: '단리와 복리의 장기 수익률 격차 분석',
      prose: '단리는 원금에만 이자가 가산되지만, 복리는 매월 발생한 이자가 다음 달 원금에 재투자되어 이자에 이자가 붙습니다.',
      visual: {
        type: 'cards',
        cards: [
          { icon: '⏳', title: '단리', body: '단리는 입력한 원금에 대해 기간 비례로 세전 이자를 산정합니다. 상품별 계산 기준과는 차이가 있을 수 있습니다.' },
          { icon: '🚀', title: '월복리', body: '월복리는 매월 이자가 재투자되는 것으로 가정한 수학적 추정이며, 실제 예금의 이자 지급 주기나 재투자 조건을 보장하지 않습니다.' },
        ],
      },
    },
  ],
  faq: [
    { q: 'Q1. 65세 이상이면 비과세종합저축에 가입할 수 있나요?', a: '65세 이상만으로는 충분하지 않습니다. 현행 조세특례제한법의 대상 요건을 충족해야 하며, 65세 이상은 기초연금 수급 요건 등이 적용됩니다. 법정 대상군, 가입 한도 및 최근 3개 과세기간 금융소득종합과세 제한을 <a href="' + TAX_EXEMPT_URL + '" target="_blank" rel="noopener noreferrer">조세특례제한법 제88조의2</a> 원문과 금융회사에서 확인하세요.' },
    { q: 'Q2. 상호금융 조합등예탁금은 언제나 이자소득세가 면제되나요?', a: '아닙니다. 가입연도와 대상 요건에 따라 세율이 달라집니다. 일반적으로 2026년 신규 가입분은 5%, 2027년 이후 신규 가입분은 9% 원천징수 규정이 적용되며 법정 면세 예외도 있습니다. 가입 시점과 자격을 <a href="' + COOP_DEPOSIT_URL + '" target="_blank" rel="noopener noreferrer">조세특례제한법 제89조의3</a> 및 금융기관에 확인하세요.' },
    { q: 'Q3. 정기예금을 중도해지하면 이자를 얼마나 받나요?', a: '중도해지 이율과 산식은 금융회사와 상품 약관에 따라 달라집니다. 가입한 상품의 설명서와 금융회사 안내에서 실제 적용 이율 및 원천징수액을 확인하세요. 이 계산기는 중도해지 조건을 반영하지 않습니다.' },
    { q: 'Q4. 예금자보호 한도는 얼마인가요?', a: '2025년 9월 1일부터 금융회사별 보호한도는 1억원이며, 보호대상 금융상품의 원금과 소정의 이자를 합산합니다. 금융회사 유형과 상품별 보호 여부를 확인하고, 이 계산기의 세후 이자액과 예금자보호 계산은 별개입니다. <a href="' + DEPOSIT_PROTECTION_URL + '" target="_blank" rel="noopener noreferrer">금융위원회 시행 안내</a>' },
  ],
  workedExample: {
    heading: '1,000만 원, 연 3.5%, 12개월, 단리와 월복리 비교',
    intro: '같은 원금, 금리, 기간이라도 이자 계산 방식에 따라 세전 이자와 세후 수령액이 달라집니다. 일반과세 15.4%를 적용하고 원금은 제외한 이자만 비교했습니다.',
    rows: [
      ['단리 세전 이자', '10,000,000 × 3.5% × 12/12', '350,000원'],
      ['단리 세금', '350,000 × 15.4%', '53,900원'],
      ['단리 세후 이자', '350,000 − 53,900', '296,100원'],
      ['월복리 세전 이자', '10,000,000 × ((1 + 3.5%/12)^12 − 1)', '355,670원'],
      ['월복리 세금', '355,670 × 15.4%', '54,773원'],
      ['월복리 세후 이자', '355,670 − 54,773', '300,897원'],
    ],
    total: ['12개월 세후 이자 차이', '4,797원'],
    note: '12개월 만기라면 단리와 월복리 차이는 세후 4,797원에 그칩니다. 복리 효과는 기간이 길어질수록 커지므로 3년, 5년 상품은 같은 방식으로 다시 계산해 보는 것이 좋습니다. 이자소득이 커지면 <a href="/blog/health-insurance-dependent">피부양자 금융소득 기준</a>과 <a href="/blog/loan-calculator">대출 금리</a>도 함께 비교해 보십시오.',
  },
  changelog: [
    { date: '2026-12-24', note: '2027년 1월 1일 시행 예정인 전세대출 보증 제한 글을 문맥 링크로 연결했습니다.' },
    { date: '2026-12-24', note: '2027년 2월 25일 금통위와 예금 만기(예금자보호 1억 원) 글을 문맥 링크로 연결했습니다.' },
    { date: '2026-12-23', note: '일반과세 15.4%와 예금자보호 한도 1억 원 기준을 다시 확인했습니다.' },
    { date: '2026-12-24', note: '1,000만 원, 3.5%, 12개월 단리와 월복리를 세후까지 검산하는 예시를 추가하고, 생산적금융 ISA 비과세와 비교하는 문맥 링크를 넣었습니다.' },
    { date: '2026-12-24', note: '이자소득 비과세가 적용되는 2027년 청년미래적금 3차 모집 글로 가는 문맥 링크를 추가했습니다.' },
  ],
  related: {
    type: 'related',
    heading: '이자와 함께 비교할 금융 계산',
    items: [
      { label: '건강보험 피부양자 자격과 임의계속가입', href: '/blog/health-insurance-dependent', why: '이자가 연 2,000만 원을 넘으면 피부양자 자격이 흔들릴 수 있습니다.' },
      { label: '대출 계산기: 원리금균등 vs 원금균등', href: '/blog/loan-calculator', why: '예금 이자와 대출 이자를 같은 방식으로 비교하면 갈아탈 만한지 보입니다.' },
      { label: '연말정산: 13월의 월급 원리와 공제', href: '/blog/year-end-tax', why: '이자소득은 원천징수로 끝나지만 다른 금융소득은 연말정산과 종합과세로 이어질 수 있습니다.' },
      { label: '2027년 자동차세 연납: 4.58% 공제와 절감액', href: '/blog/2027-car-tax-prepayment', why: '1월에 미리 내는 대신 남겨 둘 돈의 이자와 연납 공제액을 비교해 볼 수 있습니다.' },
    ],
  },
  bridge: {
    heading: '세율과 한도는 가입 전에 확인하세요',
    body: '일반과세 15.4%를 단순 가정한 참고 계산기입니다. 비과세, 세금우대, 금융상품별 지급조건과 건강보험 자격은 반영되지 않으므로 금융회사 및 관계 기관의 공식 기준을 확인하세요. 2027년 2월 25일 금통위와 예금 만기 전 점검은 <a href="/blog/2027-february-bok-rate-deposit-maturity">2027년 2월 25일 금통위와 예금 만기: 기준금리 3.25%, 예금자보호 1억</a>에서 이어서 볼 수 있습니다. 전세대출을 받았거나 받을 예정이라면 <a href="/blog/2027-jeonse-loan-guarantee-restriction">2027년 전세대출 보증 제한: 비거주 1주택자, 1주택자 보증비율 70%</a>에서 보증비율과 제한 대상을 함께 확인하세요.',
  },
  byline:
    '기준 확인일: 2026-12-23. 계산기는 일반과세 15.4% 단순 추정이며 비과세, 세금우대, 상품별 이자지급 및 중도해지 조건은 미지원입니다. 직접 근거: <a href="' + INTEREST_TAX_URL + '" target="_blank" rel="noopener noreferrer">소득세법 제129조</a>, <a href="' + LOCAL_TAX_URL + '" target="_blank" rel="noopener noreferrer">지방세법 제103조의13</a>, <a href="' + DEPOSIT_PROTECTION_URL + '" target="_blank" rel="noopener noreferrer">금융위원회 예금보호 안내</a>, <a href="' + TAX_EXEMPT_URL + '" target="_blank" rel="noopener noreferrer">조세특례제한법 제88조의2</a>, <a href="' + COOP_DEPOSIT_URL + '" target="_blank" rel="noopener noreferrer">제89조의3</a>, <a href="' + HEALTH_DEPENDENT_URL + '" target="_blank" rel="noopener noreferrer">건강보험 시행규칙 별표 1의2</a>. 실제 적용은 금융회사·관계 기관에서 확인하세요.',
};

export default function InterestCalculatorPage() {
  return <GroundedArticle model={model} />;
}
