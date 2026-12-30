// 계산기 허브 단일 소스 — 허브 카드와 계산기 글 하단 '다른 계산기' 배너가 함께 사용한다.
// 각 항목의 href는 실제 계산기 글(/blog/{slug})로 연결된다.
// guide: 계산기 페이지 상단 '이 계산기 설명 글' 카드가 함께 가리키는 설명 글(없으면 이 페이지의 설명 섹션으로 연결).
// posts: 이 계산기가 도움이 되는 글. 글 상단 '직접 계산하기' 버튼과 본문 아래
// '이 글과 함께 쓰는 계산기' 줄을 자동으로 붙이는 데 쓴다(양방향 링크).
export const CALCULATOR_HUB = {
  href: '/calculators',
  title: '세금·생활금융 계산기 모음',
  updated: '2026-12-24',
  disclaimer: '계산 결과는 참고용이며 실제 세액·조건과 다를 수 있습니다.',
};

export const CALCULATORS = [
  {
    slug: 'salary-calculator',
    name: '연봉 실수령액 계산기',
    desc: '2027년 1월분 4대보험 요율(국민연금 5.0%·장기요양 13.90%)로 보험료와 월 실수령액을 간편하게 추정합니다. 2026년 모드 전환 가능.',
    tag: '급여',
    icon: 'wallet',
    guide: '2027-january-paystub',
    posts: [
      '2027-january-paystub',
      '2027-health-insurance-rate',
      '2027-april-health-insurance-settlement',
      '2027-july-national-pension-standard-income',
      '2027-minimum-wage',
      '2027-income-tax-bracket-meal-allowance-proposal',
      '2027-employment-insurance-80man',
      '2027-parental-leave-benefit',
      'credit-card-income-deduction',
      '2027-national-pension-retroactive-payment',
      '2027-four-major-insurance-rates',
      '2027-year-end-tax-changes',
    ],
  },
  {
    slug: 'severance-pay-calculator',
    name: '퇴직금 계산기',
    desc: '월급과 재직기간으로 법정 퇴직금 예상액을 계산합니다.',
    tag: '급여',
    icon: 'receipt',
    guide: '2027-severance-irp-transfer',
    posts: [
      '2027-severance-irp-transfer',
      '2027-retirement-income-tax',
      '2027-midyear-leaver-year-end-tax',
      '2027-minimum-wage',
      'national-pension',
      'unemployment-benefits',
    ],
  },
  {
    slug: 'loan-calculator',
    name: '대출 상환액 계산기',
    desc: '원금·금리·기간으로 원리금균등·원금균등 월 상환액과 총이자를 비교합니다.',
    tag: '대출',
    icon: 'bank',
    guide: '2027-jeonse-loan-guarantee-restriction',
    posts: [
      '2027-jeonse-loan-guarantee-restriction',
      '2027-housing-subscription-conversion',
      '2027-student-loan-first-semester',
      '2027-housing-pension-safetrust',
      '2027-seollal-bank-atm',
    ],
  },
  {
    slug: 'interest-calculator',
    name: '예금 이자 계산기',
    desc: '단리·월복리와 이자소득세를 반영한 만기 세후 이자를 추정합니다.',
    tag: '예금',
    icon: 'chartUp',
    guide: '2027-february-bok-rate-deposit-maturity',
    posts: [
      '2027-february-bok-rate-deposit-maturity',
      '2027-youth-future-savings-3rd',
      '2027-productive-finance-isa',
      '2027-pension-savings-irp-isa-comparison',
      '2027-youth-irp-16-5',
      '2027-november-year-end-tax-isa',
      'military-savings-credit-score-boost-2027',
      '2028-february-finance-calendar',
    ],
  },
  {
    slug: 'acquisition-tax-calculator',
    name: '취득세 계산기',
    desc: '주택 취득가액과 면적으로 취득세 예상액과 생애최초 감면을 확인합니다.',
    tag: '주택세금',
    icon: 'home',
    guide: '2027-october-audit-tax-watchlist',
    posts: [
      '2027-registration-license-tax',
      '2027-july-property-tax',
      '2027-housing-pension-safetrust',
      '2027-car-tax-prepayment',
      '2027-housing-subscription-conversion',
      '2027-october-audit-tax-watchlist',
    ],
  },
  {
    slug: 'property-tax-calculator',
    name: '재산세 계산기',
    desc: '공시가격으로 1세대 1주택 특례·공정시장가액비율을 반영한 주택 재산세를 추정합니다.',
    tag: '주택세금',
    icon: 'home',
    guide: '2027-july-property-tax',
    posts: [
      '2027-july-property-tax',
      '2027-september-property-tax-second-half',
      '2027-housing-pension-safetrust',
      '2027-october-audit-tax-watchlist',
    ],
  },
  {
    slug: 'car-tax-calculator',
    name: '자동차세 계산기',
    desc: '배기량과 차령으로 비영업용 승용차 자동차세 표준세액을 추정합니다.',
    tag: '자동차',
    icon: 'car',
    guide: '2027-car-tax-prepayment',
    posts: [
      '2027-car-tax-prepayment',
      '2027-january-tax-calendar',
      '2027-january-changes',
      '2027-registration-license-tax',
    ],
  },
  {
    slug: 'electricity-bill',
    name: '에어컨 전기세 계산기',
    desc: '월 사용량과 계절 구간으로 여름철 누진제 3단계 주택용 전기요금을 참고 계산합니다.',
    tag: '전기요금',
    icon: 'snowflake',
    posts: ['2027-january-changes'],
  },
  {
    slug: 'contract-power-calculator',
    name: '상가 계약전력 안내',
    desc: '월 사용량만으로 계약전력을 정할 수 없는 이유와 한전 계약 조건을 확인합니다.',
    tag: '전기요금',
    icon: 'plug',
    kind: 'guide',
  },
  {
    slug: 'ev-charging-calculator',
    name: '전기차 충전비 계산기',
    desc: '주행거리·전비·충전 단가로 월 충전비 시나리오를 비교합니다.',
    tag: '전기요금',
    icon: 'bolt',
    posts: ['2027-car-tax-prepayment', '2027-october-audit-tax-watchlist'],
  },
  {
    slug: 'dcc-calculator',
    name: 'DCC 계산기',
    desc: '해외 원화 결제 때 3~8% 추가 부담과 현지통화 결제 차이를 계산합니다.',
    tag: '카드',
    icon: 'card',
    guide: '2027-lunar-new-year-overseas-payment',
    posts: [
      '2027-lunar-new-year-overseas-payment',
      '2027-june-fomc-exchange-rate',
      '2027-january-tax-calendar',
      '2027-january-changes',
    ],
  },
];

export function isCalculatorSlug(slug) {
  return CALCULATORS.some((item) => item.slug === slug);
}

export function getCalculator(slug) {
  return CALCULATORS.find((item) => item.slug === slug) || null;
}

// 글 → 계산기 역방향 조회. 한 글에 계산기가 여러 개 걸리면 CALCULATORS 순서대로 돌려준다.
export function getCalculatorsForPost(postSlug) {
  if (!postSlug) return [];
  return CALCULATORS.filter((item) => (item.posts || []).includes(postSlug));
}
