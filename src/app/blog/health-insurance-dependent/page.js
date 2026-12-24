import GroundedArticle from '../../_components/GroundedArticle';

export const metadata = {
  title: '건강보험 피부양자 자격 기준 | 소득과 재산 요건과 임의계속가입 조건',
  description:
    '건강보험 피부양자 소득과 재산 기준과 사업소득 예외, 재산 과표 적용 차이, 임의계속가입의 대상과 신청기한을 공식 자료에 근거해 정리합니다.',
  openGraph: {
    title: '건강보험 피부양자 자격 기준과 임의계속가입 조건',
    description: '소득과 재산 요건 및 개인별 확인이 필요한 예외를 공식 자료와 함께 안내합니다.',
    url: 'https://moneytong.com/blog/health-insurance-dependent',
    type: 'article',
    images: [
      {
        url: '/images/og-health-dependent.png',
        width: 1200,
        height: 630,
        alt: '건강보험 피부양자 자격 조건',
      },
    ],
  },
};

const sources = {
  rule: 'https://www.law.go.kr/LSW/flDownload.do?flSeq=169566181&bylClsCd=110201',
  law: 'https://www.law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=1000188260',
  continued: 'https://www.nhis.or.kr/lm/lmxsrv/main/moviePopup.do?seqMovie=57',
  nhis: 'https://www.nhis.or.kr/static/alim/paper/oldpaper/202309/sub/section3_3.html',
  property: 'https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00144419Q6G1PuD&fileSn=1',
};

const model = {
  title: '건강보험 피부양자 자격 기준과 임의계속가입 조건',
  postMeta: '2026-09-02 · 머니통',
  articleType: 'comparison',
  slug: 'health-insurance-dependent',
  lastModified: '2026-12-24',
  faqHeading: '피부양자 자격, 경계선에서 많이 묻는 4가지',
  heroImage: '/images/health-dependent-hero.png',
  heroImageAlt: '은퇴 부모님과 자녀가 건강보험 고지서를 상담하는 따뜻한 일러스트',
  hero: {
    tag: '건강보험과 피부양자 자격',
    big: '피부양자 여부는<br /><em>소득, 재산과 법정 예외를 함께 확인해야 합니다</em>',
    sub: '일반 소득 요건, 재산 과표 기준, 임의계속가입 대상과 신청기한',
  },
  summary: {
    heading: '핵심 기준과 확인할 점',
    items: [
      '<b>소득</b>: 법령상 소득자료로 산정한 연간 합계가 <b>2,000만 원 이하</b>여야 합니다. 소득 종류별 산입과 예외가 있으므로 단순 합산만으로 개인 자격을 단정할 수 없습니다.',
      '<b>재산</b>: 통상 재산세 과세표준 합계 5억 4천만 원 이하가 기준입니다. 이를 넘고 9억 원 이하라면 소득 요건이 더 엄격해지며, 가족관계에 따른 별도 한도도 확인해야 합니다.',
      '<b>임의계속가입</b>: 피부양자 자격을 잃었다는 이유만으로 누구나 이용할 수 있는 제도가 아닙니다. 퇴직 등 법정 대상과 신청기한을 먼저 확인하세요.',
    ],
  },
  intro:
    '건강보험 피부양자 자격은 소득과 재산 요건을 함께 심사하며, 사업소득과 가족관계 등 세부 규정과 예외가 적용됩니다. 아래 내용은 2026년 12월 23일 확인한 법령과 공공기관 안내를 요약한 것으로, 개별 자격 판정이나 보험료를 대신하지 않습니다. 기준은 <a href="' + sources.rule + '" target="_blank" rel="noopener noreferrer">건강보험료 피부양자 인정기준(법령 별표)</a> 및 <a href="' + sources.law + '" target="_blank" rel="noopener noreferrer">국민건강보험법령</a>을 확인하고, 본인 사례는 국민건강보험공단에 문의하십시오.',
  sections: [
    {
      h2: '피부양자 소득과 재산 기준',
      prose: '아래는 일반적인 기준을 간단히 정리한 것입니다. 소득은 법령과 공단이 정한 소득자료와 산입 방식에 따르며, 가족관계에 따라 재산 기준 및 예외가 달라질 수 있습니다. <a href="' + sources.rule + '" target="_blank" rel="noopener noreferrer">법령 별표 1의2</a>와 <a href="' + sources.law + '" target="_blank" rel="noopener noreferrer">시행령·시행규칙</a>을 함께 확인하세요.',
      visual: {
        type: 'table',
        head: ['구분', '일반 기준 요약', '주의할 점'],
        rows: [
          ['<strong>소득</strong>', '연간 소득 합계 2,000만 원 이하', '소득 종류별 산입 방식과 법정 예외가 있습니다.'],
          ['<strong>사업소득</strong>', '사업자등록 여부 등에 따라 별도 요건 적용', '미등록 사업소득 500만 원 이하 예외 등 세부 규정이 있으나 모든 상황에 자동 적용되는 것은 아닙니다.'],
          ['<strong>재산</strong>', '과세표준 합계 5억 4천만 원 이하', '5억 4천만 원 초과~9억 원 이하인 경우 연소득 1,000만 원 이하 요건이 적용됩니다.'],
          ['<strong>가족관계별 한도</strong>', '일부 관계는 별도 재산 한도 적용', '예를 들어 형제·자매 등은 더 낮은 한도가 적용될 수 있어 관계 유형을 확인해야 합니다.'],
        ],
      },
      note: '재산세 과세표준은 집값이나 공시가격에 일률적으로 60%를 곱한 값이라고 볼 수 없습니다. 2026년 행정안전부 안내상 1세대 1주택 주택분은 공시가격 구간별 43~45% 비율이 적용되고, 다주택, 법인 주택과 토지, 건축물은 구분하여 산정합니다. 정확한 과표는 재산 종류와 해당 연도 자료를 확인하세요. <a href="' + sources.property + '" target="_blank" rel="noopener noreferrer">행정안전부 2026년 지방세 과표 안내</a>.',
    },
    {
      h2: '소득 항목을 단순한 “금융소득”만으로 판단하지 마세요',
      prose: '피부양자 소득 판정은 이자와 배당뿐 아니라 법령상 산입되는 공적연금, 사업소득 등 여러 항목을 고려합니다. 등록 사업자의 사업소득은 원칙적으로 자격 판단에 불리할 수 있고, 미등록 사업소득이나 장애인과 국가유공자 등에는 별도 규정이 있습니다. 사업자등록 후 소득이 조금이라도 생기면 언제나 즉시 자격을 잃는다는 식으로 일반화할 수 없습니다. <a href="' + sources.nhis + '" target="_blank" rel="noopener noreferrer">공단의 소득 항목 안내</a>와 <a href="' + sources.rule + '" target="_blank" rel="noopener noreferrer">현행 인정기준</a>을 확인하십시오.',
      visual: {
        type: 'callout',
        tone: 'info',
        icon: 'ℹ️',
        body: '<b>개인별 확인이 필요한 사례</b><br />• 기혼자의 경우 부부의 소득 요건이 함께 영향을 줄 수 있지만, 다른 피부양자 자격이나 가입 상태까지 일괄적으로 단정할 수는 없습니다.<br />• 공적연금과 사적연금, ISA, 금융상품은 세법상 소득 귀속과 건강보험 자격 판정이 항상 같은 방식으로 처리된다고 볼 수 없습니다. 계좌 이전만으로 보험료가 “100% 제외”된다고 보장하지 않습니다.<br />• 예금 만기 이자나 임대와 사업소득의 귀속 연도와 자격 변동 시점은 개인 자료와 공단 심사로 확인해야 합니다.',
      },
    },
    {
      h2: '임의계속가입은 대상과 신청기한을 먼저 확인',
      prose: '임의계속가입은 퇴직 등으로 직장가입자 자격을 잃은 사람 가운데 법정 가입기간 요건을 충족하는 경우에 신청할 수 있는 제도입니다. 퇴직 전 18개월 동안 직장가입 기간을 통산해 1년 이상 보유했는지 등 대상 요건을 확인해야 하며, 피부양자 자격을 상실한 사람 모두에게 열려 있는 대안은 아닙니다. 가입하면 보험료는 법정 산식에 따라 산정되며 본인이 부담합니다. <a href="' + sources.continued + '" target="_blank" rel="noopener noreferrer">국민건강보험공단 임의계속가입 안내</a>. 2027년 지역가입자 건강보험료율은 7.19%, 재산보험료부과점수당 금액은 211.5원으로 2026년과 같습니다. <a href="/blog/2027-health-insurance-rate">2027년 건강보험료율·장기요양보험료율 정리</a>에서 보험료 계산 예시를 확인할 수 있습니다. 1월 고지서의 소득·재산 반영 시점, 자격 변동 신고, 임의계속가입 보험료 계산(최근 12개월 평균 보수월액의 50% 경감)은 <a href="/blog/2027-regional-health-insurance-january">2027년 지역가입자·피부양자 — 1월 고지서 전에 확인할 3가지</a>에서 더 자세히 다뤘습니다.',
      visual: {
        type: 'cards',
        cards: [
          { icon: '1', title: '퇴직 등 대상 여부', body: '직장가입자였던 사람의 사용관계 종료와 퇴직 전 직장가입 기간 등 법정 요건을 확인합니다.' },
          { icon: '2', title: '보험료 비교', body: '퇴직 후 지역보험료와 임의계속가입 보험료를 공단에서 각각 확인한 뒤 비교하세요. 이전 직장보험료와 같다고 단정할 수 없습니다.' },
          { icon: '3', title: '법정 신청기한', body: '최초로 고지된 지역보험료의 납부기한부터 2개월이 지나기 전까지 신청해야 합니다. 고지서를 받은 날부터 2개월이라고 계산하지 마세요.' },
        ],
      },
      note: '임의계속가입은 최대 36개월까지 가능할 수 있으나, 실제 자격, 보험료, 신청 접수는 공단 확인이 필요합니다. <a href="' + sources.continued + '" target="_blank" rel="noopener noreferrer">공단 안내</a> 및 관련 법령을 확인하십시오.',
    },
  ],
  faq: [
    { q: 'Q1. 소득이 2,000만 원을 넘으면 언제나 피부양자에서 제외되나요?', a: '일반 소득 기준은 연간 2,000만 원 이하이지만, 소득의 종류, 산입 방식과 장애인, 유공자 등 법정 예외, 가족관계에 따른 요건이 적용될 수 있습니다. 개인 판정은 국민건강보험공단에 확인하세요.' },
    { q: 'Q2. 주택 공시가격에 60%를 곱하면 재산 과표를 알 수 있나요?', a: '그렇게 일률 계산할 수 없습니다. 2026년 1세대 1주택 주택분은 공시가격 구간별 43~45%가 적용되고 다주택, 법인 주택과 토지, 건축물은 별도로 계산됩니다. 실제 과표는 재산 종류 및 공식 고지 자료로 확인해야 합니다.' },
    { q: 'Q3. 피부양자 자격이 없어지면 임의계속가입을 신청하면 되나요?', a: '아닙니다. 임의계속가입은 퇴직 등 사용관계 종료와 직장가입 기간 요건을 충족하는 사람을 위한 제도입니다. 피부양자 자격 상실만으로 대상이 되는 것은 아니며 보험료와 신청기한도 확인해야 합니다.' },
    { q: 'Q4. 임의계속가입 신청기한은 언제인가요?', a: '최초로 고지된 지역보험료의 납부기한으로부터 2개월이 지나기 전까지입니다. 고지서를 받은 날짜를 기준으로 계산한다고 안내하지 않으며, 본인에게 적용되는 정확한 기한을 공단에 확인하십시오.' },
  ],
  workedExample: {
    heading: '공시가격 7억과 13억, 재산 과표로 자격 확인',
    intro: '피부양자 재산 기준은 공시가격이 아니라 공시가격에 공정시장가액비율을 곱한 과표로 판단합니다. 2026년 1세대 1주택 공정시장가액비율은 공시가격 구간에 따라 43~45%이므로, 45%를 적용해 두 사례를 계산했습니다.',
    rows: [
      ['공시가격 7억 원', '7억 × 45%', '3억 1,500만 원'],
      ['공시가격 13억 원', '13억 × 45%', '5억 8,500만 원'],
    ],
    total: ['과표 5억 4,000만 원 초과 시 추가 요건', '연소득 1,000만 원 이하'],
    note: '7억 원 주택은 과표 3억 1,500만 원으로 5억 4,000만 원 이하 구간에 들어갑니다. 13억 원 주택은 5억 8,500만 원이 되어 5억 4,000만 원 초과 9억 원 이하 구간에 해당하므로, 연소득이 1,000만 원을 넘으면 재산 요건에서 탈락합니다. 공시가격이 오르면 과표와 함께 <a href="/blog/basic-pension-deduction">기초연금 재산 환산액</a>도 커진다는 점을 같이 기억하십시오.',
  },
  changelog: [
    { date: '2026-12-23', note: '피부양자 소득 2,000만 원, 재산 과표 구간과 임의계속가입 신청기한을 공단 안내로 다시 확인했습니다.' },
    { date: '2026-12-24', note: '공시가격 7억, 13억 원의 과표를 계산해 자격 경계를 확인하는 예시를 추가했습니다.' },
    { date: '2026-12-24', note: '2027년 1월 고지서 전에 확인할 지역가입자와 피부양자 점검 글을 임의계속가입 섹션에 연결했습니다.' },
  ],
  related: {
    type: 'related',
    heading: '피부양자 판정과 이어지는 제도',
    items: [
      { label: '예금 이자 계산기: 세후 이자와 비과세 비교', href: '/blog/interest-calculator', why: '금융소득 2,000만 원 선을 넘는지 계산할 때 세전과 세후 이자를 구분해야 합니다.' },
      { label: '국민건강보험 본인부담상한제 환급금 조회', href: '/blog/health-insurance-refund', why: '피부양자에서 빠져 지역가입자가 되면 본인부담상한제 환급 대상도 함께 달라집니다.' },
      { label: '국민연금 예상수령액: 수령 나이와 조회 방법', href: '/blog/national-pension', why: '공적연금소득도 피부양자 소득 기준에 합산되므로 수령액을 미리 확인해 두면 좋습니다.' },
    ],
  },
  bridge: {
    heading: '공식 자격 확인 경로',
    body: '피부양자 자격과 보험료는 소득자료, 재산, 가족관계 및 적용 시점에 따라 달라질 수 있습니다. <a href="https://www.nhis.or.kr" target="_blank" rel="noopener noreferrer">국민건강보험공단</a>에서 본인 자료로 확인하세요.',
  },
  byline:
    '이 글은 국민건강보험 피부양자 인정기준과 공공기관 안내를 요약한 일반 정보입니다. 개인 작성자와 전문 검토자 정보는 이 페이지에서 확인할 수 없습니다. 이 내용만으로 자격이나 보험료를 확정할 수 없으므로 국민건강보험공단에 확인하십시오. 참고 자료: <a href="' + sources.rule + '" target="_blank" rel="noopener noreferrer">법령 별표</a> · <a href="' + sources.property + '" target="_blank" rel="noopener noreferrer">행정안전부 2026 과표 안내</a> · <a href="' + sources.continued + '" target="_blank" rel="noopener noreferrer">공단 임의계속가입 안내</a>.',
};

export default function HealthInsuranceDependentPage() {
  return <GroundedArticle model={model} />;
}
