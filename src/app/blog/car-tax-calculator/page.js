import GroundedArticle from '../../_components/GroundedArticle';

export const metadata = {
  title: '자동차세 계산기 | 비영업용 승용차 표준세율·차령 경감 추정',
  description:
    '비영업용 승용차의 법정 표준세율·차령 경감으로 2026년 자동차세를 단순 추정합니다. 지자체 조례상 세율 가산, 차량별 감면 및 실제 연납 고지액은 반영하지 않으므로 관할 지자체에서 확인하세요.',
  openGraph: {
    title: '자동차세 계산기 — 비영업용 승용차 표준세율 참고 추정',
    description: '비영업용 승용차 법정 표준세율·차령경감의 참고 추정입니다. 조례 가산·감면·실제 연납 고지액은 미반영입니다.',
    url: 'https://moneytong.com/blog/car-tax-calculator',
    type: 'article',
    images: [
      {
        url: '/images/og-car-tax.png',
        width: 1200,
        height: 630,
        alt: '자동차세 계산기 · 배기량·차령으로 계산',
      },
    ],
  },
};

const SOURCE_URL = 'https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1031296783';
const ARTICLE_127_URL = 'https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1026499835';
const ARTICLE_151_URL = 'https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1028917493';
const DISABILITY_URL = 'https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032180299';
const VETERAN_URL = 'https://www.law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=1000175200';

const model = {
  title: '자동차세 계산기 — 비영업용 승용차 표준세율 추정',
  postMeta: '2026-08-22 · 머니통',
  articleType: 'calculator',
  slug: 'car-tax-calculator',
  lastModified: '2026-12-24',
  faqHeading: '자동차세, 상황별로 많이 묻는 4가지',
  heroImage: '/images/car-tax-hero.png',
  heroImageAlt: '자동차 앞에서 스마트폰으로 자동차세를 확인하는 따뜻한 일러스트',
  hero: {
    tag: '자동차세(소유분)',
    big: '내 차 <em>자동차세</em>,<br />배기량·차령으로 표준세액을 추정하세요',
    sub: '비영업용 승용차 표준세율 · 차령 경감 · 1월 연납 공제 참고값',
  },
  summary: {
    heading: '📌 자동차세 3줄 정리',
    items: [
      '<b>세액 산정</b> — 엔진 배기량(cc) × cc당 세액(1000cc↓ 80원 · 1600cc↓ 140원 · 1600cc↑ 200원)',
      '<b>차령 감면</b> — 최초 등록 3년 차부터 매년 5%씩 감면, 12년 차 이상은 최대 50% 반값 적용',
      '<b>연납 공제</b> — 1월 납부의 법정 공제율 5%는 대상기간분 기준(연간 실효 약 4.57%); 실제 금액은 고지서 확인',
    ],
  },
  intro:
    '아래 계산기는 비영업용 승용차의 법정 표준세율과 차령 경감으로 연간 세액을 추정합니다. 지방세법은 조례에 따라 표준세율을 가산할 수 있어 실제 지역 세액과 다를 수 있습니다.\n\n1월 연납은 자동차세분 공제율 5%가 해당 납부 대상기간에 적용되므로 연간 세액 기준 실효 공제액은 약 4.57%입니다. 계산 결과는 참고용이며 차종·지역 조례·감면·납부일을 반영하지 않습니다.',
  sections: [
    {
      h2: '자동차세는 어떻게 계산하나요? — 배기량 구간별 단가',
      prose: '비영업용 승용차의 아래 금액은 지방세법상 표준세율입니다. 지방자치단체 조례로 표준세율을 가산할 수 있으므로 모든 지역의 최종 단가가 고정이라고 볼 수 없습니다. <a href="' + ARTICLE_127_URL + '" target="_blank" rel="noopener noreferrer">지방세법 제127조</a>',
      visual: {
        type: 'table',
        head: ['배기량 구간', 'cc당 기본 세액', '연간 기본 본세액 예시'],
        rows: [
          ['<strong>1,000cc 이하 (경차)</strong>', '80원 / cc', '1,000cc 기준 80,000원 (모닝, 레이 등)'],
          ['<strong>1,600cc 이하 (준중형/소형)</strong>', '140원 / cc', '1,600cc 기준 224,000원 (아반떼, K3 등)'],
          ['<strong>1,600cc 초과 (중대형)</strong>', '200원 / cc', '2,000cc 400,000원 / 2,500cc 500,000원 / 3,000cc 600,000원'],
        ],
      },
      note: '※ 표준세율 기준입니다. 지자체 조례의 가산 가능성, 영업용·화물·전기차 등 다른 차종은 이 표와 다릅니다. 지역별 적용 여부는 해당 지자체에 확인하세요.',
    },
    {
      h2: '내 자동차세는 얼마? — 바로 계산해 보기',
      prose: '배기량과 최초 등록일부터 산정한 차령을 입력하세요. 표준세율·차령 경감·지방교육세 및 1월 연납 단순 추정액을 계산합니다. 지자체 조례 가산은 반영하지 않습니다.',
      visual: { type: 'carTaxCalc' },
    },
    {
      h2: '오래된 차일수록 세금이 줄어듭니다 — 차령 경감 제도',
      prose: '차령은 신차 출고일이 아니라 최초 등록 시점을 기준으로 산정하며, 비영업용 승용차의 자동차세 본세에 경감이 적용됩니다.',
      visual: {
        type: 'bars',
        rows: [
          { label: '신차 ~ 2년 차', value: '0% (정액 부과)', width: '10%' },
          { label: '3년 차', value: '5% 감면', width: '25%' },
          { label: '5년 차', value: '15% 감면', width: '45%' },
          { label: '8년 차', value: '30% 감면', width: '70%' },
          { label: '12년 차 이상', value: '50% 최대 감면 (반값)', width: '100%' },
        ],
      },
      note: '※ 차령 경감 공식: 경감율 = (차령 − 2) × 5% (최대 50%). 기준은 최초 등록 시점이며, 세부 산정은 차량 등록자료와 지방세법 제127조를 확인하세요.',
    },
    {
      h2: '자동차세 연납 공제 — 적용기간과 실효율',
      prose: '연납의 법정 공제율 5%는 남은 납부 대상기간에 적용됩니다. 1월 연납의 연간 세액 대비 실효 할인율은 약 4.57%이며, 실제 신청·납부 기간은 매년 지자체 공지를 확인하세요.',
      visual: {
        type: 'callout',
        tone: 'good',
        icon: '💡',
        body: '<b>연납 공제 참고</b><br />• 법정 5% 공제는 연간 세액 전체가 아니라 각 납부 시점 이후의 해당 기간분에 적용됩니다.<br />• 1월 연납의 연간 세액 대비 실효 공제율은 약 4.57%입니다.<br />• 신청일·납부기한은 매년 달라질 수 있으므로 해당 연도의 위택스 또는 지자체 고지를 확인하세요.',
      },
    },
    {
      h2: '정기분 자동차세 납부 일정',
      prose: '연납을 하지 않은 경우 1년에 두 번 반기별로 나누어 고지서가 발송됩니다.',
      visual: {
        type: 'timeline',
        items: [
          '<b>6월 16일 ~ 6월 30일</b> — 제1기분 납부 (1월 1일 ~ 6월 30일 보유분)',
          '<b>12월 16일 ~ 12월 31일</b> — 제2기분 납부 (7월 1일 ~ 12월 31일 보유분)',
          '<b>연세액 10만원 이하 경차</b> — 분할 고지 없이 6월에 1년 치 전액 한 번에 부과',
        ],
      },
    },
  ],
  faq: [
    { q: 'Q1. 연중에 차량을 양도하거나 말소하면 연납액은 어떻게 되나요?', a: '양도·말소 시점에 따라 보유기간 이후분을 일할 계산할 수 있습니다. 환급액·절차·필요 서류와 신청 방법은 관할 지자체에 확인하세요. 자동 환급 통지를 보장하지 않습니다. <a href="' + SOURCE_URL + '" target="_blank" rel="noopener noreferrer">지방세법 제127~130조</a>' },
    { q: 'Q2. 전기차나 하이브리드차의 자동차세는 얼마인가요?', a: '순수 전기차(EV)와 수소차는 엔진 배기량이 없으므로 지방세법상 "그 밖의 승용자동차"로 분류되어 배기량과 무관하게 연간 정액 10만원(지방교육세 30% 포함 총 13만원)만 부과됩니다. 하이브리드 차량은 탑재된 가솔린/디젤 엔진의 배기량(cc)을 기준으로 일반 내연기관과 동일하게 계산됩니다.' },
    { q: 'Q3. 신차를 7월에 구매 등록했다면 자동차세는 언제부터 내나요?', a: '신규 등록일로부터 그 반기 말일까지의 일수를 일할 계산하여 첫 고지서가 발급됩니다. 예를 들어 7월 1일에 신차를 등록했다면 12월 정기분에 7월~12월(6개월 치) 세액만 고지됩니다.' },
    { q: 'Q4. 장애인·국가유공자 차량은 자동차세 감면을 받을 수 있나요?', a: '감면 여부는 법령상 대상자, 차량 용도·종류, 공동명의자의 법정 친족관계와 세대 요건, 감면 차량 수 등에 따라 달라집니다. 일부 보훈대상 유형은 전액 면제가 아니라 50% 경감일 수 있습니다. <a href="' + DISABILITY_URL + '" target="_blank" rel="noopener noreferrer">지방세특례제한법 제17조</a> 및 <a href="' + VETERAN_URL + '" target="_blank" rel="noopener noreferrer">제29조</a> 원문과 관할 지자체에서 확인하세요.' },
  ],
  workedExample: {
    heading: '2,000cc 승용차 5년차, 자동차세와 지방교육세',
    intro: '비영업용 승용차 세율은 1,600cc 초과 구간에서 cc당 200원입니다. 차령 경감은 3년차부터 1년마다 5%씩, 최대 50%까지 적용됩니다. 아래는 감면과 연납을 적용하지 않은 정기분 기준입니다.',
    rows: [
      ['1. 기본 세액', '2,000cc × 200원', '400,000원'],
      ['2. 차령 경감', '5% × (5년 − 2년) = 15% → 400,000 × 0.85', '340,000원'],
      ['3. 지방교육세', '340,000 × 30%', '102,000원'],
    ],
    total: ['정기분 합계', '442,000원'],
    note: '같은 차가 12년차가 되면 경감이 50% 한도에 도달해 200,000원과 지방교육세 60,000원, 합계 260,000원이 됩니다. 5년차 442,000원과 비교하면 182,000원 적습니다. 1월에 연납하면 자동차세에만 5%를 납부 시점 비율로 공제하므로, <a href="/blog/ev-charging-calculator">전기차 충전비</a>처럼 다른 유지비와 함께 연간 지출을 계산해 두는 것이 좋습니다.',
  },
  changelog: [
    { date: '2026-12-23', note: '배기량 구간 세율과 차령 경감 한도 50%, 지방교육세 30%를 지방세법 기준으로 다시 확인했습니다.' },
    { date: '2026-12-24', note: '2,000cc 5년차·12년차 세액을 검산하는 예시와 연납 판단에 도움이 되는 링크를 추가했습니다.' },
  ],
  related: {
    type: 'related',
    heading: '차량 유지비와 함께 보는 글',
    items: [
      { label: '전기차 충전 요금 계산기 — 단가별 월 충전비', href: '/blog/ev-charging-calculator', why: '전기차는 자동차세가 적게 나오는 대신 충전비가 유지비의 중심이 됩니다.' },
      { label: '예금 이자 계산기 — 세후 이자·만기 수령액', href: '/blog/interest-calculator', why: '1월 연납 공제 5%를 예금이자와 비교하면 미리 낼 만한지 판단하기 쉽습니다.' },
    ],
  },
  bridge: {
    heading: '연납은 1월에, 차령 경감은 조건을 확인한 뒤 신청하세요',
    body: '연납 공제율은 납부 시점에 따라 달라지고, 차령 경감은 매년 1월 1일 기준 차령으로 계산됩니다. 고지서의 차령·배기량과 위 계산 결과를 비교하고, 연납 신청과 감면은 위택스·관할 지자체 안내에서 확인하십시오.',
  },
  byline:
    '기준 확인일: 2026-12-23. 이 계산기는 비영업용 승용차의 법정 표준세율만 추정하며 지자체 조례 가산·차량별 감면·연납 고지액은 확정하지 않습니다. 근거: <a href="' + ARTICLE_127_URL + '" target="_blank" rel="noopener noreferrer">지방세법 제127조</a>, <a href="' + ARTICLE_151_URL + '" target="_blank" rel="noopener noreferrer">제151조</a>, <a href="' + DISABILITY_URL + '" target="_blank" rel="noopener noreferrer">지방세특례제한법 제17조</a>, <a href="' + VETERAN_URL + '" target="_blank" rel="noopener noreferrer">제29조</a>. 지역 적용 세액·연납 일정은 위택스 및 지자체에서 확인하세요.',
};

export default function CarTaxCalculatorPage() {
  return <GroundedArticle model={model} />;
}
