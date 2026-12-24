import GroundedArticle from '../../_components/GroundedArticle';

export const metadata = {
  title: '건강보험 환급금 조회와 신청 | 2026 본인부담상한액과 확인 방법',
  description:
    '2026 진료연도 본인부담상한액, 요양병원 장기입원 기준, 상한제 적용 제외 항목과 국민건강보험공단 환급금 확인 방법을 안내합니다.',
  openGraph: {
    title: '건강보험 환급금 조회, 신청과 2026 본인부담상한액',
    description: '공단 공식 안내에 따른 상한액과 환급 여부 확인 방법을 정리합니다.',
    url: 'https://moneytong.com/blog/health-insurance-refund',
    type: 'article',
    images: [
      {
        url: '/images/og-health-insurance-refund.png',
        width: 1200,
        height: 630,
        alt: '건강보험 본인부담상한제 환급금 확인 안내',
      },
    ],
  },
};

const sources = {
  nhisCap: 'https://www.nhis.or.kr/nhis/minwon/wbhapa01000m01.do?mode=view&articleNo=10946900',
  mohwStats: 'https://www.mohw.go.kr/board.es?mid=a10503010100&bid=0027&act=view&list_no=1491727',
  statute: 'https://www.law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=1000841709',
  rules: 'https://www.law.go.kr/LSW/lsLinkCommonInfo.do?lspttninfSeq=139335&chrClsCd=010202',
};

const model = {
  title: '건강보험 환급금 조회와 신청: 본인부담상한제와 과오납 환급',
  postMeta: '2026-09-02 · 머니통',
  articleType: 'comparison',
  slug: 'health-insurance-refund',
  lastModified: '2026-12-24',
  faqHeading: '환급금, 언제와 얼마나 받는지 자주 묻는 4가지',
  heroImage: '/images/health-insurance-refund-hero.png',
  heroImageAlt: '시니어가 스마트폰으로 건강보험 환급금을 확인하는 따뜻한 일러스트',
  hero: {
    tag: '건강보험과 본인부담상한제',
    big: '환급 대상과 금액은<br /><em>공단에서 개인별로 확인하세요</em>',
    sub: '2026 진료연도 상한액, 급여 본인부담금, 신청 경로와 적용 제외',
  },
  summary: {
    heading: '먼저 확인할 핵심',
    items: [
      '<b>본인부담상한제</b>: 연간 건강보험 적용 본인일부부담금 중 법령상 합산되는 금액이 개인별 상한을 넘으면 초과액 지급 대상이 될 수 있습니다.',
      '<b>2026 진료연도 상한액</b>: 보험료 분위별 90만 원부터 843만 원까지이며, 요양병원 120일 초과 입원에는 별도 상한액이 적용됩니다.',
      '<b>환급 여부</b>: 병원비 액수만으로 확률과 수령액을 예측할 수 없습니다. 비급여 등 제외 항목과 보험료 분위가 반영되므로 공단 조회로 확인하십시오.',
    ],
  },
  intro:
    '본인부담상한제는 건강보험 적용 본인일부부담금의 연간 부담액이 개인별 상한액을 넘는 경우 초과액을 지급하는 제도입니다. 비급여와 선별급여 등 제외 항목이 있고, 개인별 보험료 분위와 진료 내역이 반영되므로 단순히 병원비 총액만으로 환급 여부를 판단할 수 없습니다. 아래 수치는 2026년 12월 23일 확인한 <a href="' + sources.nhisCap + '" target="_blank" rel="noopener noreferrer">국민건강보험공단 본인부담상한제 안내</a> 기준입니다.',
  sections: [
    {
      h2: '2026 진료연도 본인부담상한액',
      prose: '아래 금액은 보험료 분위별 연간 상한액입니다. 가입자의 보험료 분위가 확정되기 전에는 본인에게 어느 구간이 적용될지 알 수 없습니다. 요양병원에 120일을 초과해 입원한 경우에는 별도 구간의 상한액을 적용하므로 공단 안내에서 구분해 확인하세요.',
      visual: {
        type: 'table',
        head: ['보험료 분위', '2026 진료연도 일반 상한액'],
        rows: [
          ['1분위', '<strong>90만 원</strong>'],
          ['2~3분위', '<strong>112만 원</strong>'],
          ['4~5분위', '<strong>173만 원</strong>'],
          ['6~7분위', '<strong>326만 원</strong>'],
          ['8분위', '<strong>446만 원</strong>'],
          ['9분위', '<strong>536만 원</strong>'],
          ['10분위', '<strong>843만 원</strong>'],
        ],
      },
      note: '요양병원 120일 초과 입원은 별도 상한액(2026년 기준 143만~1,096만 원)이 적용됩니다. 연도별 상한액과 분위 판정의 자세한 사항은 <a href="' + sources.nhisCap + '" target="_blank" rel="noopener noreferrer">공단 공식 상한액 안내</a>에서 확인하십시오. 병원비 500만 원 등을 가정한 단순 뺄셈만으로 실제 환급액을 계산할 수 없습니다.',
    },
    {
      h2: '상한액 계산에 포함되지 않는 항목과 정산',
      prose: '상한제는 건강보험 적용 본인일부부담금에 관한 제도입니다. 비급여, 선별급여, 전액 본인부담 등은 상한액 산정에서 제외될 수 있습니다. 진료기관에서 바로 처리되는 사전급여와 연도 종료 후 보험료 분위 등을 반영해 정산하는 사후환급 절차가 있으며, 세부 적용은 진료 내역과 제도 기준에 따라 다릅니다. <a href="' + sources.rules + '" target="_blank" rel="noopener noreferrer">국민건강보험법 시행령 제19조</a> 및 <a href="' + sources.nhisCap + '" target="_blank" rel="noopener noreferrer">공단 안내</a>를 참고하십시오. 연말정산 간소화 서비스에서 조회되지 않는 의료비는 2027년 1월 15~17일에 운영 예정인 의료비 신고센터 일정이 안내되어 있으므로, <a href="/blog/2026-year-end-tax-changes">2026년 귀속 연말정산 변경사항과 간소화 일정</a>에서 확인하세요.',
      visual: {
        type: 'callout',
        tone: 'info',
        icon: 'ℹ️',
        body: '<b>환급액을 여기서 확정할 수 없는 이유</b><br />• 병원비 전체가 상한제 대상은 아닙니다.<br />• 상한액은 진료연도와 보험료 분위, 요양병원 장기입원 여부에 따라 달라집니다.<br />• 최종 정산과 지급 대상 여부는 공단이 개인의 급여비용을 확인해 결정합니다.',
      },
      note: '참고로 보건복지부가 2026년 8월 발표한 2025 진료분 지급 통계는 226만 2,605명, 총 3조 760억 원, 1인당 약 136만 원입니다. 이는 2025 진료분에 대한 과거 통계이지 개인의 환급 예상액이나 매년 보장되는 금액이 아닙니다. <a href="' + sources.mohwStats + '" target="_blank" rel="noopener noreferrer">보건복지부 발표자료</a>.',
    },
    {
      h2: '미지급 환급금은 공단 공식 경로에서 확인',
      prose: '본인부담상한제 환급금과 보험료 과오납 환급금은 발생 사유가 다릅니다. 병원비가 많거나 퇴사, 이직, 재산 변동이 있었다는 사정만으로 환급이 발생한다고 단정할 수 없습니다. 공단 공식 웹사이트나 현재 안내하는 모바일 서비스를 통해 로그인 후 환급금 조회와 신청 메뉴에서 본인 건을 확인하거나 고객센터에 문의하세요. 환급 예상 확률, 처리 완료 시간, 입금일을 보장할 수는 없습니다.',
      visual: {
        type: 'cards',
        cards: [
          { icon: '1', title: '공단 온라인 조회', body: '<a href="https://www.nhis.or.kr" target="_blank" rel="noopener noreferrer">국민건강보험공단 공식 웹사이트</a>에 직접 접속해 환급금 조회와 신청 메뉴를 확인합니다.' },
          { icon: '2', title: '모바일 서비스', body: '앱 이름과 메뉴는 변경될 수 있으므로 공단 공식 웹페이지에서 현재 안내하는 서비스를 통해 접속합니다. 검색 광고나 문자 링크로 로그인하지 마세요.' },
          { icon: '3', title: '전화 문의', body: '공단 고객센터 1577-1000에서 개인별 환급 여부와 가족과 상속인 신청에 필요한 절차를 문의할 수 있습니다.' },
        ],
      },
      note: '대리 신청, 가족 계좌, 사망자 환급 등은 수진자 상태, 금액 및 구비서류에 따라 절차가 달라질 수 있습니다. 일률적으로 본인 계좌만 가능하거나 특정 서류만으로 처리된다고 단정하지 말고 공단의 최신 안내를 확인하십시오.',
    },
    {
      h2: '환급 안내를 사칭한 문자와 링크에 주의',
      prose: '환급을 미끼로 개인정보나 금융정보를 입력하게 하는 메시지가 의심되면 링크를 열지 말고 공단의 공식 웹사이트 주소를 직접 입력하거나 고객센터로 확인하십시오. 안내문이나 메시지의 진위는 이 페이지에서 판별할 수 없습니다.',
      visual: {
        type: 'callout',
        tone: 'warn',
        icon: '!',
        body: '<b>공식 경로를 직접 이용하세요</b><br />계좌 비밀번호와 보안정보를 메시지 링크에 입력하지 말고, 의심되는 안내는 공단에 확인하십시오.',
      },
    },
  ],
  faq: [
    { q: 'Q1. 환급금은 언제 입금되나요?', a: '정산 및 안내와 신청 절차는 진료연도와 개인별 상황에 따라 달라집니다. 신청 후 2~3일 등 특정 입금 기간을 보장할 수 없으며, 본인의 지급 진행 상황은 공단에서 확인하십시오.' },
    { q: 'Q2. 요양병원 입원비도 포함되나요?', a: '건강보험 적용 본인일부부담금이 상한제에 포함될 수 있지만, 요양병원 120일 초과 입원은 별도 상한액 구간이 적용됩니다. 비급여 등 제외 항목도 있으므로 개별 진료내역을 확인해야 합니다.' },
    { q: 'Q3. 가족 계좌로 받을 수 있나요?', a: '가족, 대리인, 상속인 지급은 수진자의 상태와 신청 유형, 금액 등에 따라 절차와 서류가 다를 수 있습니다. 공단에 본인 상황을 설명하고 최신 안내를 받으십시오.' },
    { q: 'Q4. 3년이 지나면 환급금이 자동으로 국고에 귀속되나요?', a: '국민건강보험법 제91조는 법에서 정한 권리의 소멸시효를 규정하지만, 그 조문만으로 모든 환급의 기산일을 지급 통지일로 단정하거나 국고 귀속을 일반화하기 어렵습니다. 구체적인 권리 유형과 시효는 공단 또는 법률 전문가에게 확인하십시오. <a href="' + sources.statute + '" target="_blank" rel="noopener noreferrer">국민건강보험법 제91조</a>.' },
  ],
  workedExample: {
    heading: '본인부담 200만 원, 2~3분위라면 얼마 돌려받나',
    intro: '2026년 진료분 본인부담상한액은 소득분위별로 다릅니다. 아래는 2~3분위(상한 112만 원)와 8분위(상한 446만 원) 가입자가 각각 본인부담 의료비를 냈다고 가정한 단순 계산입니다. 비급여와 선별급여 등 상한액에서 제외되는 항목은 없는 것으로 가정했습니다.',
    rows: [
      ['2~3분위 가입자', '본인부담 200만 원 − 상한 112만 원', '880,000원'],
      ['8분위 가입자', '본인부담 500만 원 − 상한 446만 원', '540,000원'],
    ],
    total: ['환급 대상', '상한액을 넘은 부분'],
    note: '본인부담이 상한액보다 적으면 환급금은 없습니다. 2~3분위 가입자는 112만 원을 넘은 88만 원을, 8분위 가입자는 446만 원을 넘은 54만 원을 돌려받는 구조입니다. 요양병원 120일 초과 입원은 별도 상한(143만~1,096만 원)이 적용되고, <a href="/blog/long-term-care-insurance">장기요양 본인부담</a>은 이 상한제와 별개이므로 함께 확인해야 합니다.',
  },
  changelog: [
    { date: '2026-12-23', note: '2026년 소득분위별 본인부담상한액과 요양병원 120일 초과 기준을 공단 자료로 다시 확인했습니다.' },
    { date: '2026-12-24', note: '분위별 상한액으로 환급액을 계산하는 예시를 추가했습니다.' },
  ],
  related: {
    type: 'related',
    heading: '환급금과 함께 확인할 제도',
    items: [
      { label: '2026년 귀속 연말정산 변경사항과 간소화 일정', href: '/blog/2026-year-end-tax-changes', why: '간소화 서비스에서 조회되지 않는 의료비 신고센터 일정과 2026년 귀속 연말정산 변경 내용을 확인할 수 있습니다.' },
      { label: '노인장기요양보험 등급별 한도와 본인부담', href: '/blog/long-term-care-insurance', why: '요양병원 120일 초과 입원은 장기요양 본인부담과 상한제 적용이 함께 움직입니다.' },
      { label: '건강보험 피부양자 자격과 임의계속가입', href: '/blog/health-insurance-dependent', why: '자격이 바뀌면 보험료와 본인부담 구조가 달라지므로 함께 확인해야 합니다.' },
    ],
  },
  bridge: {
    heading: '개인별 환급 내역은 공단에서 확인',
    body: '이 페이지는 예상액과 확률을 계산하지 않습니다. <a href="' + sources.nhisCap + '" target="_blank" rel="noopener noreferrer">공단 공식 제도 안내</a>를 확인하고 본인의 지급 여부는 공단의 환급금 조회에서 확인하십시오.',
  },
  byline:
    '이 글은 국민건강보험공단과 보건복지부 및 관련 법령의 일반 안내를 요약했습니다. 개인 작성자와 검토자 정보는 이 페이지에서 확인할 수 없습니다. 기준: 2026년 12월 23일 확인. <a href="' + sources.nhisCap + '" target="_blank" rel="noopener noreferrer">공단 상한액 안내</a> · <a href="' + sources.mohwStats + '" target="_blank" rel="noopener noreferrer">보건복지부 2025 진료분 통계</a> · <a href="' + sources.statute + '" target="_blank" rel="noopener noreferrer">국민건강보험법 제91조</a>.',
};

export default function HealthInsuranceRefundPage() {
  return <GroundedArticle model={model} />;
}
