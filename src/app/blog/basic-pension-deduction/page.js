import GroundedArticle from '../../_components/GroundedArticle';

export const metadata = {
  title: '2026 기초연금 소득인정액 | 선정기준·공제·재산 산정',
  description:
    '2026년 기초연금 선정기준액, 근로소득 공제, 기본재산액, 금융재산 및 자동차 산정 기준을 보건복지부 고시와 공식 안내로 정리했습니다.',
  openGraph: {
    title: '2026 기초연금 소득인정액과 재산 산정 기준',
    description: '근로소득·재산 공제와 선정기준액을 공식 자료에 따라 확인하세요.',
    url: 'https://moneytong.com/blog/basic-pension-deduction',
    type: 'article',
    images: [
      {
        url: '/images/og-basic-pension-deduction.png',
        width: 1200,
        height: 630,
        alt: '2026 기초연금 소득인정액 안내',
      },
    ],
  },
};

const BOKJIRO_URL = 'https://www.bokjiro.go.kr/ssis-tbu/twataa/wlfareInfo/moveTWAT52011M.do?wlfareInfoId=WLF00001164&wlfareInfoReldBztpCd=01o';
const NOTICE_URL = 'https://www.law.go.kr/LSW/admRulLsInfoR.do?admRulSeq=2100000283276';
const LAW_DEBT_URL = 'https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1029098327';
const LINKED_PENSION_URL = 'https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lspttninfSeq=109439';
const INCOME_REDUCTION_URL = 'https://www.law.go.kr/LSW/lsLinkProc.do?lsNm=%EA%B8%B0%EC%B4%88%EC%97%B0%EA%B8%88%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&lsClsCd=L&mode=11&joNo=001100';

const model = {
  title: '2026 기초연금 소득인정액과 공제·재산 산정 기준',
  postMeta: '2026-09-02 · 머니통',
  articleType: 'guide',
  slug: 'basic-pension-deduction',
  lastModified: '2026-12-23',
  heroImage: '/images/basic-pension-deduction-hero.png',
  heroImageAlt: '기초연금 안내를 함께 확인하는 어르신 부부의 일러스트',
  hero: {
    tag: '기초연금·소득인정액',
    big: '소득인정액은<br /><em>소득과 재산을 함께</em> 봅니다',
    sub: '2026년 선정기준액 · 근로소득 공제 · 재산 산정 공식',
  },
  summary: {
    heading: '📌 2026년 핵심 기준',
    items: [
      '<b>선정기준액</b> — 단독가구 월 247만 원, 부부가구 월 395만 2,000원.',
      '<b>근로소득</b> — 월 116만 원 기본공제 후 남은 근로소득의 30%를 추가 공제합니다.',
      '<b>재산</b> — 지역별 기본재산액·금융재산 2,000만 원 공제와 법령상 재산환산 규칙 등을 함께 적용합니다. 개인별 심사 결과를 단순 사례로 확정할 수 없습니다.',
    ],
  },
  intro:
    '기초연금은 통장 잔액이나 월급 한 가지가 아니라 소득인정액을 기준으로 대상 여부와 지급액을 판단합니다. 소득인정액은 소득평가액과 재산의 소득환산액을 합한 금액이며, 소득 종류와 재산·부채 항목별 법정 산정 규칙이 적용됩니다.\n\n아래는 2026년 고시와 복지로 안내에서 확인되는 기준을 설명합니다. 공제 항목을 이용한 수급 보장이나 자산 처분 전략을 제안하는 글이 아니며, 최종 결과는 본인 자료를 바탕으로 한 심사로 확인해야 합니다.',
  sections: [
    {
      h2: '2026년 선정기준액과 소득인정액',
      prose: '2026년 기초연금 선정기준액은 단독가구 월 2,470,000원, 부부가구 월 3,952,000원입니다. 소득인정액은 월 소득평가액과 재산의 월 소득환산액을 합산합니다.',
      visual: {
        type: 'table',
        head: ['2026년 가구 구분', '월 선정기준액'],
        rows: [
          ['단독가구', '2,470,000원'],
          ['부부가구', '3,952,000원'],
          ['공식 기준', '<a href="' + NOTICE_URL + '" target="_blank" rel="noreferrer">보건복지부 2026년 고시</a> · <a href="' + BOKJIRO_URL + '" target="_blank" rel="noreferrer">복지로 기초연금 안내</a>'],
        ],
      },
    },
    {
      h2: '근로소득 공제 — 2026년 월 116만 원 기본공제',
      prose: '근로소득이 있는 경우 2026년 고시상 월 116만 원을 기본공제하고, 그 금액을 뺀 근로소득의 30%를 추가로 소득 산정에서 제외합니다. 부부가구는 배우자 각각의 근로소득에 이 규칙을 따로 적용합니다. 예를 들어 다른 소득·재산을 고려하지 않고 월 근로소득이 200만 원이라면 계산 예시는 (200만 원 − 116만 원) × 70% = 58만 8,000원입니다. 이는 근로소득 항목의 단순 예시이지 전체 소득인정액이나 수급 판정액이 아닙니다.',
      visual: {
        type: 'callout',
        tone: 'good',
        icon: 'ℹ️',
        body: '근로소득 산정 예시: 월 200만 원 근로소득만 놓고 보면 (200만 원 − 116만 원) × 70% = <b>58만 8,000원</b>이 근로소득평가액 계산에 반영됩니다. 다른 소득·재산을 포함한 최종 소득인정액과는 다릅니다. <a href="' + NOTICE_URL + '" target="_blank" rel="noreferrer">2026년 고시 제6조</a>',
      },
    },
    {
      h2: '재산은 지역·종류별 기준을 적용합니다',
      prose: '재산의 소득환산액은 일반재산, 금융재산, 법령상 인정되는 부채 등을 정해진 방식으로 반영합니다. 기본재산액은 전체 일반재산 등을 산정할 때 적용하는 공제 항목이며 특정 주택 한 채 가격에서만 일률적으로 빼는 금액이 아닙니다. 2026년 고시상 지역 기준 기본재산액은 대도시·특례시 1억 3,500만 원, 중소도시 8,500만 원, 농어촌 7,250만 원이고, 금융재산은 2,000만 원까지 재산 산정에서 제외합니다.',
      visual: {
        type: 'table',
        head: ['항목', '2026년 기준과 유의점'],
        rows: [
          ['기본재산액', '대도시·특례시 1억 3,500만 원 / 중소도시 8,500만 원 / 농어촌 7,250만 원'],
          ['금융재산', '2,000만 원까지 재산 산정에서 제외'],
          ['재산환산', '일반재산·금융재산·법령상 인정 부채 등을 함께 정해진 산식으로 계산'],
          ['공식 근거', '<a href="' + NOTICE_URL + '" target="_blank" rel="noreferrer">고시 제8·9조</a> · <a href="' + BOKJIRO_URL + '" target="_blank" rel="noreferrer">복지로 계산 안내</a>'],
        ],
      },
      note: '※ 모든 대출이나 임대보증금이 자동으로 전액 공제되는 것은 아닙니다. 부채 범위·증빙과 임대보증금 산정 규칙은 법령과 담당 기관에서 확인하세요.',
    },
    {
      h2: '자동차와 국민연금은 별도 기준을 확인하세요',
      prose: '2026년 고시상 차량가액 4,000만 원 이상 자동차는 재산의 소득환산액 산정에서 별도 기준이 적용될 수 있습니다. 다만 차령 10년 이상, 생업용 등 고시가 정한 예외가 있으므로 배기량만으로 판단하지 말고 차량가액과 예외 요건을 확인해야 합니다. 또 국민연금 급여액 등에 따른 기초연금 산정은 별도의 법정 규칙을 적용하며, 기준연금액의 150%라는 수치만으로 개인의 감액액을 계산할 수 없습니다.',
      visual: {
        type: 'callout',
        body: '관련 근거: <a href="' + NOTICE_URL + '" target="_blank" rel="noreferrer">2026년 고시 제11조</a> · <a href="' + LINKED_PENSION_URL + '" target="_blank" rel="noreferrer">기초연금법 시행령 제10조</a> · <a href="' + INCOME_REDUCTION_URL + '" target="_blank" rel="noreferrer">시행령 제11조</a>',
      },
    },
    {
      h2: '개인별 결과를 확인하는 방법',
      prose: '온라인 모의계산은 입력한 항목과 가정에 따른 참고값입니다. 소득 종류, 재산의 명의·가액, 부채의 인정 여부 및 직역연금 해당 여부에 따라 결과가 달라질 수 있으므로 신청 전후로 복지로 또는 읍·면·동 주민센터에 본인 상황을 확인하세요.',
      visual: {
        type: 'callout',
        body: '<a href="' + BOKJIRO_URL + '" target="_blank" rel="noreferrer">복지로 기초연금 안내 및 신청</a>',
      },
    },
  ],
  faq: [
    { q: 'Q1. 자녀의 소득과 재산도 합산하나요?', a: '기초연금은 신청인과 배우자의 소득·재산을 기준으로 심사합니다. 다만 고시상 요건에 해당하는 자녀 소유 주택에 무상 거주하는 경우 무료임차소득이 산정될 수 있으므로 공식 안내에서 예외를 확인하세요.' },
    { q: 'Q2. 월급 200만 원이면 근로소득은 얼마로 계산하나요?', a: '2026년 근로소득 공제만 단순 적용하면 (200만 원 − 116만 원) × 70% = 58만 8,000원입니다. 다른 소득과 재산을 더한 전체 소득인정액 또는 수급 판정액을 뜻하지는 않습니다.' },
    { q: 'Q3. 금융재산이 있으면 어떻게 반영되나요?', a: '금융재산 2,000만 원 공제 등 법정 산식을 적용합니다. 다른 재산·부채와 함께 계산해야 하므로 금융재산만으로 전체 결과를 확정할 수 없습니다.' },
    { q: 'Q4. 기준에 맞게 자산을 옮기거나 지출하면 수급이 보장되나요?', a: '그렇게 단정할 수 없습니다. 재산 처분·증여에도 법정 산정 규칙이 적용될 수 있으며 수급을 보장하는 방법으로 안내하지 않습니다. 개인 자료를 가지고 복지로·주민센터에서 확인하세요.' },
  ],
  related: {
    type: 'related',
    items: [
      { label: '2026 기초연금 대상·기준액·신청 방법', href: '/blog/basic-pension' },
      { label: '국민연금 예상수령액 — 수령 나이·조회 방법', href: '/blog/national-pension' },
      { label: '2026 노인장기요양보험 등급별 한도·신청', href: '/blog/long-term-care-insurance' },
    ],
  },
  bridge: {
    heading: '💡 공식 모의계산은 참고값으로 활용하세요',
    body: '가구원, 소득 종류, 보유 재산과 인정 부채의 범위에 따라 계산 결과가 달라집니다. 최종 수급 여부와 금액은 공식 심사로 확인해야 합니다.',
  },
  byline:
    '이 글은 머니통이 2026년 12월 23일 기준의 보건복지부 고시·복지로 안내와 관련 법령을 바탕으로 정리했습니다. 실제 수급 여부와 지급액을 보장하지 않습니다. 공식 자료: ' + NOTICE_URL + ' · ' + BOKJIRO_URL + ' · ' + LAW_DEBT_URL,
};

export default function BasicPensionDeductionPage() {
  return <GroundedArticle model={model} />;
}
