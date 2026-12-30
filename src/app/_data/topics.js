// 주제 허브(/blog/topic/[slug]) 단일 소스.
// 홈 '주제별로 보기' 카드, 글 화면 브레드크럼, 허브 페이지가 함께 읽는다.
// 각 글의 분류는 site.js ALL_POSTS의 tags를 그대로 사용한다(새 분류를 따로 만들지 않는다).
import { ALL_POSTS } from './site';
import { POST_DATES } from './series';
import { CALCULATORS } from './calculators';

export const TOPICS = [
  {
    slug: 'tax',
    label: '세금',
    series: '2027-money-guide',
    icon: 'receipt',
    blurb: '연말정산, 종합소득세, 부가가치세, 재산세·취득세 신고 일정과 계산',
    seoTitle: '세금 주제 글 모음: 연말정산·종합소득세·재산세',
    seoDescription:
      '연말정산, 종합소득세, 부가가치세, 재산세·취득세·자동차세 신고 일정과 계산 방법을 공식 자료 기준으로 정리한 글을 모았습니다. 입문 글과 세금 계산기, 최신 업데이트를 확인하세요.',
    intro:
      '세금은 신고 기간과 기준일이 정해져 있어, 내 상황에 해당하는 일정을 먼저 확인하는 것이 중요합니다. 이 주제에는 연말정산, 종합소득세, 부가가치세, 재산세·취득세·자동차세처럼 반복해서 찾게 되는 글을 모았습니다. 처음이라면 입문 글부터 읽고, 계산기는 예상 금액을 확인하는 용도로 활용해 주세요.',
    tags: ['tax', 'property-tax', 'acquisition-tax', 'business'],
    starters: ['2027-january-changes', 'year-end-tax', '2027-january-tax-calendar'],
    calculators: ['acquisition-tax-calculator', 'property-tax-calculator', 'car-tax-calculator'],
  },
  {
    slug: 'insurance',
    label: '4대보험',
    series: '2027-money-guide',
    icon: 'shield',
    blurb: '건강보험료, 장기요양보험, 국민연금, 고용보험 기준과 환급',
    seoTitle: '4대보험 주제 글 모음: 건강보험료·월급명세서·피부양자',
    seoDescription:
      '건강보험료율, 장기요양보험, 피부양자 자격, 월급명세서 공제처럼 매달 확인이 필요한 4대보험 글을 공식 자료 기준으로 모았습니다. 입문 글과 급여 계산기, 최신 업데이트를 확인하세요.',
    intro:
      '건강보험료와 장기요양보험료는 매년 요율과 기준이 바뀌어, 월급명세서에서 달라지는 항목을 확인하는 것이 먼저입니다. 이 주제에는 건강보험료율, 피부양자 자격, 보험료 정산과 환급처럼 반복해서 찾게 되는 글을 모았습니다. 처음이라면 입문 글부터 읽고, 계산기로 예상 공제액을 확인해 보세요.',
    tags: ['health-insurance', 'insurance'],
    starters: ['2027-january-paystub', '2027-health-insurance-rate', 'health-insurance-dependent'],
    calculators: ['salary-calculator'],
  },
  {
    slug: 'pension',
    label: '연금',
    series: '2027-money-guide',
    icon: 'building',
    blurb: '국민연금, 기초연금, 퇴직연금·IRP·연금저축',
    seoTitle: '연금 주제 글 모음: 국민연금·기초연금·IRP',
    seoDescription:
      '국민연금 예상수령액, 기초연금 수급 조건, 청년 IRP와 퇴직금 이전처럼 노후 준비에 필요한 연금 글을 공식 자료 기준으로 모았습니다. 입문 글과 퇴직금 계산기, 최신 업데이트를 확인하세요.',
    intro:
      '연금은 가입 기간과 소득, 나이에 따라 받는 금액이 달라져 제도별 조건을 하나씩 확인하는 것이 좋습니다. 이 주제에는 국민연금, 기초연금, 청년 IRP와 퇴직금 이전처럼 노후 준비와 관련된 글을 모았습니다. 처음이라면 입문 글부터 읽고, 계산기로 예상 금액을 가늠해 보세요.',
    tags: ['pension'],
    starters: ['national-pension', 'basic-pension', '2027-youth-irp-16-5'],
    calculators: ['severance-pay-calculator', 'salary-calculator'],
  },
  {
    slug: 'housing',
    label: '주택금융',
    series: '2027-housing-finance',
    icon: 'home',
    blurb: '청약, 전세대출, 주택연금, 주택 관련 세금',
    seoTitle: '주택금융 주제 글 모음: 청약·전세대출·주택연금',
    seoDescription:
      '청약통장 전환, 전세대출 보증 제한, 주택연금과 재산세처럼 집과 관련된 금융·세금 정보를 공식 자료 기준으로 모았습니다. 입문 글과 대출·주택세금 계산기, 최신 업데이트를 확인하세요.',
    intro:
      '주택금융은 청약, 대출, 보증, 연금처럼 제도마다 조건과 기준일이 달라 내 상황에 맞는 글을 찾아보는 것이 중요합니다. 이 주제에는 청약통장 전환, 전세대출 보증 제한, 주택연금과 주택 관련 세금 글을 모았습니다. 처음이라면 입문 글부터 읽고, 계산기로 상환액과 세금을 확인해 보세요.',
    tags: ['housing', 'jeonse', 'subscription', 'loan'],
    starters: ['2027-housing-subscription-conversion', '2027-jeonse-loan-guarantee-restriction', '2027-housing-pension-safetrust'],
    calculators: ['loan-calculator', 'acquisition-tax-calculator', 'property-tax-calculator'],
  },
  {
    slug: 'welfare',
    label: '정부지원금',
    series: '2027-money-guide',
    icon: 'gift',
    blurb: '근로장려금, 장학금, 실업급여 등 신청 조건과 일정',
    seoTitle: '정부지원금 주제 글 모음: 근로장려금·실업급여·생계급여',
    seoDescription:
      '근로장려금, 구직급여, 기준 중위소득과 생계급여, 국가장학금처럼 신청 조건과 일정이 정해진 정부지원금 글을 공식 자료 기준으로 모았습니다. 입문 글과 최신 업데이트를 확인하세요.',
    intro:
      '정부지원금은 소득과 재산 기준, 신청 기간을 함께 확인해야 받을 수 있는지 판단할 수 있습니다. 이 주제에는 근로장려금, 구직급여, 생계급여, 장학금과 학자금대출처럼 신청 조건이 정해진 글을 모았습니다. 처음이라면 입문 글부터 읽고, 해당 급여의 공식 안내에서 최종 조건을 확인해 주세요.',
    tags: ['welfare'],
    starters: ['work-incentive', 'unemployment-benefits', '2027-median-income-livelihood'],
    calculators: ['salary-calculator'],
  },
  {
    slug: 'living',
    label: '급여·생활금융',
    series: '2027-money-guide',
    icon: 'wallet',
    blurb: '최저임금, 카드, 예금·환율, 전기요금과 생활 계산기',
    seoTitle: '급여·생활금융 주제 글 모음: 최저임금·카드·전기요금',
    seoDescription:
      '최저임금과 주휴수당, 카드 분실·포인트, 예금 금리와 환율, 전기요금처럼 매달 생활비와 급여에 바로 닿는 글을 모았습니다. 입문 글과 생활금융 계산기를 함께 확인하세요.',
    intro:
      '급여와 생활비는 제도가 바뀌는 시점과 계산 방식에 따라 실제 부담이 달라집니다. 이 주제에는 최저임금, 카드, 예금·환율, 전기요금처럼 생활에서 자주 확인하게 되는 글과 계산기를 모았습니다. 처음이라면 입문 글부터 읽고, 계산기로 내 조건의 금액을 직접 확인해 보세요.',
    tags: ['salary', 'calculator', 'card', 'deposit', 'electricity', 'exchange', 'finance', 'investment', 'bank'],
    starters: ['2027-minimum-wage', 'credit-card-loss-report-guide', '2027-january-paystub'],
    calculators: CALCULATORS.map((item) => item.slug),
  },
];

const POST_BY_SLUG = new Map(ALL_POSTS.map((p) => [p.slug, p]));
const CALC_BY_SLUG = new Map(CALCULATORS.map((c) => [c.slug, c]));

// 글 하나가 여러 주제에 걸칠 때 브레드크럼에 쓸 대표 주제를 정한다.
// 기본은 TOPICS 순서에서 처음 일치하는 주제이고, 예외만 여기서 지정한다.
const PRIMARY_TOPIC_OVERRIDES = {
  'work-incentive': 'welfare',
  '2027-youth-irp-16-5': 'pension',
  '2027-housing-pension-safetrust': 'housing',
  '2027-student-loan-first-semester': 'welfare',
  '2027-data-portability-right': 'living',
};

export function getTopic(slug) {
  return TOPICS.find((t) => t.slug === slug) || null;
}

export function postDate(slug) {
  return POST_DATES[slug] || '';
}

export function byNewest(a, b) {
  const byDate = postDate(b.slug).localeCompare(postDate(a.slug));
  return byDate !== 0 ? byDate : a.slug.localeCompare(b.slug);
}

// 주제에 속한 글: 글 tags가 주제 tags와 하나라도 겹치면 포함한다(한 글이 여러 허브에 나올 수 있음).
export function getTopicPosts(topic) {
  if (!topic) return [];
  return ALL_POSTS.filter((p) => (p.tags || []).some((t) => topic.tags.includes(t))).sort(byNewest);
}

export function getTopicStarters(topic) {
  if (!topic) return [];
  return (topic.starters || []).map((slug) => POST_BY_SLUG.get(slug)).filter(Boolean);
}

export function getTopicCalculators(topic) {
  if (!topic) return [];
  return (topic.calculators || []).map((slug) => CALC_BY_SLUG.get(slug)).filter(Boolean);
}

export function getTopicUpdated(topic) {
  const dates = getTopicPosts(topic)
    .map((p) => POST_DATES[p.slug])
    .filter(Boolean)
    .sort();
  return dates[dates.length - 1] || '2026-12-30';
}

// 글의 대표 주제(브레드크럼용). 어느 주제에도 속하지 않으면 null.
export function getPrimaryTopic(post) {
  const slug = typeof post === 'string' ? post : post && post.slug;
  if (!slug) return null;
  const override = PRIMARY_TOPIC_OVERRIDES[slug];
  if (override) return getTopic(override);
  const source = POST_BY_SLUG.get(slug) || post || {};
  const tags = source.tags || [];
  return TOPICS.find((t) => tags.some((tag) => t.tags.includes(tag))) || null;
}
