import SeriesRelated from '../../_components/SeriesRelated';

export const metadata = {
  title: '2027 근로장려금: 최대 180/310/360만 원, 9월 신청분부터 | 국세청 공식 안내',
  description: '2027년 귀속 근로장려금 소득요건은 단독 2,600만, 홑벌이 3,700만, 맞벌이 5,200만 원, 최대지급액은 180만, 310만, 360만 원입니다. 2026년 귀속(2027년 5월 정기신청)은 165/285/330만 원이며, 임금근로자는 2027년 9월 신청분부터 적용됩니다.',
  openGraph: {
    title: '2027 근로장려금: 최대 180/310/360만 원, 9월 신청분부터',
    description: '2026년 귀속과 2027년 귀속 금액, 임금근로자와 소상공인 적용 시점과 공식 확인 경로를 안내합니다.',
    url: 'https://moneytong.com/blog/work-incentive',
    type: 'article',
    images: [
      {
        url: '/images/og-moneytong.jpg',
        width: 1200,
        height: 630,
        alt: '2027 근로장려금 개정 금액과 신청 시점 안내',
      },
    ],
  },
};

const sources = {
  notice: 'https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2201&bbsId=1028&nttSn=1354576',
  halfYear: 'https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1352882&mi=',
  amounts: 'https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7781&mi=2450',
  qualifications: 'https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=2452&cntntsId=7783',
  lateApplication: 'https://b.nts.go.kr/masan/na/ntt/selectNttInfo.do?nttSn=1355806&mi=2201',
  review: 'https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7784&mi=2451',
  law: 'https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1024354481',
  reform: 'https://www.mofe.go.kr/com/cmm/fms/FileDown.do?atchFileId=ATCH_000000000033279&fileSn=1',
  detail: 'https://www.mofe.go.kr/com/cmm/fms/FileDown.do?atchFileId=ATCH_000000000032335&fileSn=6',
  nts2027: 'https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2207&bbsId=1011&nttSn=1354752',
  schedule: 'https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238977&mi=40397',
};

// Google FAQ 리치 결과는 2026년에 표시가 종료되었습니다. 숨은 FAQPage 마크업을 따로 두지 않고
// 화면에 보이는 FAQ 4개와 같은 문답만 구조화 데이터로 출력합니다.
const faqItems = [
  {
    n: 'Q1',
    q: '아르바이트생도 근로장려금을 신청할 수 있나요?',
    a: '고용형태만으로 결정되지 않습니다. 근로, 사업, 종교인 소득과 가구유형별 총소득, 재산 및 법정 신청 제외 요건을 함께 심사합니다. 정확한 대상 여부는 국세청에서 확인해야 합니다.',
  },
  {
    n: 'Q2',
    q: '재산 기준에 가까우면 어떻게 되나요?',
    a: '가구원 재산 합계가 1억 7천만 원 이상 2억 4천만 원 미만이면 산정액의 50% 지급 규정이 적용되고, 2억 4천만 원 이상은 지급 대상에서 제외됩니다. 재산 기준일은 반기 신청이면 소득 발생연도의 전년도 6월 1일, 정기 신청과 6월 정산이면 소득 발생연도 6월 1일이고 부채는 차감하지 않습니다.',
  },
  {
    n: 'Q3',
    q: '기한 후 신청 감액은 얼마인가요?',
    a: '국세청 안내상 산정액의 95%가 지급됩니다. 2025년 귀속분의 기한 후 신청은 2026년 12월 1일 마감됐으므로, 다른 귀속연도의 일정은 국세청 공지에서 확인하십시오.',
  },
  {
    n: 'Q4',
    q: '2027년 9월 신청분부터 금액이 오르나요?',
    a: '예. 2026년 세법개정으로 2027년 귀속분부터 소득요건(단독 2,600만, 홑벌이 3,700만, 맞벌이 5,200만 원)과 최대지급액(단독 180만, 홑벌이 310만, 맞벌이 360만 원)이 적용됩니다. 임금근로자는 2027년 9월 신청분부터, 소상공인은 2028년 5월 정기신청분부터 적용되며, 2027년 3월 반기 신청과 2027년 5월 정기신청은 2026년 귀속분이므로 기존 금액(165/285/330만 원)이 적용됩니다.',
  },
];

export default function WorkIncentivePage() {
  const articleSchema = {
    '@context': 'https://schema.org',
    '@type': 'Article',
    headline: '2027 근로장려금: 최대 180/310/360만 원, 9월 신청분부터',
    datePublished: '2026-07-29T00:00:00.000Z',
    dateModified: '2026-12-29T00:00:00.000Z',
    author: { '@type': 'Organization', name: '머니통' },
    publisher: { '@type': 'Organization', name: '머니통', url: 'https://moneytong.com' },
    mainEntityOfPage: { '@type': 'WebPage', '@id': 'https://moneytong.com/blog/work-incentive' },
  };

  const breadcrumbSchema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: 'https://moneytong.com' },
      { '@type': 'ListItem', position: 2, name: '블로그', item: 'https://moneytong.com/blog' },
      { '@type': 'ListItem', position: 3, name: '2027 근로장려금: 최대 180/310/360만 원, 9월 신청분부터' },
    ],
  };

  const faqSchema = {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: faqItems.map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(articleSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqSchema) }} />

      <article className="post">
        <h1>2027 근로장려금: 최대 180/310/360만 원, 9월 신청분부터</h1>
        <p className="post-meta">2026-07-29 · 머니통</p>

        <div className="hero-card">
          <span className="tag">근로장려금 제도 안내</span>
          <p className="big">2027년 귀속부터<br /><em>최대 180만·310만·360만 원으로 오릅니다</em></p>
          <p className="sub">2026년 12월 29일 기준 · 2026년 귀속(2027년 3월 반기, 5월 정기신청)과 2027년 귀속(2027년 9월 신청분) 구분</p>
        </div>

        <p>근로장려금은 신청자 본인만이 아니라 가구유형별 소득, 재산과 법정 제외 요건을 함께 심사하는 제도입니다. 2026년 세법개정으로 2027년 귀속분부터 소득요건과 최대지급액이 올라가지만, 적용 시점은 임금근로자와 소상공인이 다릅니다. 이 글의 금액·일정은 <a href={sources.amounts} target="_blank" rel="noopener noreferrer">국세청 제도 안내</a>, <a href={sources.notice} target="_blank" rel="noopener noreferrer">2026년 신청 공지</a>, <a href={sources.reform} target="_blank" rel="noopener noreferrer">기획재정부 2026년 세법개정 국회 통과 보도자료</a>와 <a href={sources.detail} target="_blank" rel="noopener noreferrer">세법개정안 상세자료</a>를 바탕으로 정리했습니다. 개인별 지급 여부나 금액을 확정하는 자료는 아니므로 홈택스에서 확인하십시오.</p>
        <p>2027년 3월 1~15일 반기 신청은 2026년 귀속분이고, 2026년 9월에 상반기분을 신청한 가구는 근로소득만 있다면 2027년 3월과 5월에 다시 신청하지 않아도 됩니다. 신청 경로에 따라 달라지는 일정과 2027년 6월 정산의 기준연도를 아래에서 따로 정리했습니다.</p>

        <div className="self-check">
          <h3>신청 전에 확인할 항목</h3>
          <p className="lead">아래는 기초 확인사항이며 최종 심사는 국세청이 합니다.</p>
          <ul>
            <li>근로·사업·종교인 소득 등 신청 대상 소득이 있는지</li>
            <li>신청 가구유형별 총소득 기준을 충족하는지</li>
            <li>내 귀속연도와 신청분에 적용되는 금액인지(2026년 귀속인지 2027년 귀속인지)</li>
            <li>가구원 재산 합계와 재산 기준일을 확인했는지</li>
            <li>국적·전문직 사업 등 법정 신청 제외 사유가 있는지</li>
          </ul>
          <p className="verdict">→ 총소득은 자격 판단 기준이고, 실제 지급액 산정에는 총급여액 등 별도 기준이 적용됩니다. 애매한 경우 <a href={sources.qualifications} target="_blank" rel="noopener noreferrer">국세청 신청자격 안내</a>를 확인하세요.</p>
        </div>

        <h2>가구 유형별 소득 상한과 최대 지급액: 2026년 귀속과 2027년 귀속</h2>
        <p>2026년 세법개정으로 2027년 1월 1일 이후 개시하는 과세기간(2027년 귀속)부터 소득요건과 최대지급액이 올라갑니다. 2027년 3월 반기 신청과 2027년 5월 정기 신청은 모두 2026년 귀속분이므로 기존 금액이 적용되고, 2027년 귀속 임금근로자는 2027년 9월 신청분부터 개정 금액이 적용됩니다.</p>
        <table className="post-table">
          <thead><tr><th>구분</th><th>2026년 귀속 (2027년 5월 정기신청)</th><th>2027년 귀속 (임금근로자 2027년 9월 신청분부터)</th></tr></thead>
          <tbody>
            <tr><td><strong>단독 소득요건</strong></td><td>2,200만 원 미만</td><td>2,600만 원 미만</td></tr>
            <tr><td><strong>홑벌이 소득요건</strong></td><td>3,200만 원 미만</td><td>3,700만 원 미만</td></tr>
            <tr><td><strong>맞벌이 소득요건</strong></td><td>4,400만 원 미만</td><td>5,200만 원 미만</td></tr>
            <tr><td><strong>단독 최대 지급액</strong></td><td>165만 원</td><td>180만 원</td></tr>
            <tr><td><strong>홑벌이 최대 지급액</strong></td><td>285만 원</td><td><strong>310만 원</strong></td></tr>
            <tr><td><strong>맞벌이 최대 지급액</strong></td><td>330만 원</td><td>360만 원</td></tr>
          </tbody>
        </table>
        <p className="note-inline">최대 지급액은 한도이며 모든 신청자가 이 금액을 받는다는 뜻은 아닙니다. 2027년 귀속 개정 내용은 2027년 1월 1일 이후 개시하는 과세기간에 적용되고, 소득요건은 총소득 기준입니다. 지급액은 소득구간별 법정 산식(점증·점감 구조)과 가구유형·소득자료·정산 결과에 따라 달라지므로 <a href={sources.amounts} target="_blank" rel="noopener noreferrer">국세청 근로장려금 안내</a>, <a href={sources.detail} target="_blank" rel="noopener noreferrer">기획재정부 세법개정안 상세자료</a>와 <a href={sources.law} target="_blank" rel="noopener noreferrer">조세특례제한법 제100조의5</a>를 참고하세요.</p>
        <p>신청자격 판정에 쓰는 <strong>총소득</strong>과 지급액 계산에 쓰는 <strong>총급여액 등</strong>은 같은 지표가 아닙니다. 내 연봉에서 4대보험료와 세금이 얼마나 빠지는지는 <a href="/blog/salary-calculator">2027 연봉 실수령액 계산기</a>에서, 근로소득이 기초연금 소득인정액에 어떻게 반영되는지는 <a href="/blog/basic-pension-deduction">기초연금 소득인정액 안내</a>에서 이어서 확인할 수 있습니다. 아르바이트 급여가 최저임금 기준에 맞는지 확인하려면 <a href="/blog/2027-minimum-wage">2027년 최저임금 10,700원과 주휴수당</a>을, 2027년 1월 급여에서 국민연금·건강보험료가 얼마나 빠지는지는 <a href="/blog/2027-january-paystub">2027년 1월 월급명세서</a>를 참고하세요. 소득이 있는 청년이 목돈을 준비한다면 <a href="/blog/2027-youth-future-savings-3rd">2027년 청년미래적금 3차 모집과 기여금 15%·25%</a>도 함께 확인하세요.</p>

        <h2>임금근로자와 소상공인, 적용 시점이 다릅니다</h2>
        <div className="callout">
          <span className="ic">i</span>
          <div>
            <strong>임금근로자: 2027년 9월 신청분부터</strong><br />
            2027년 귀속분부터 개정된 소득요건(단독 2,600만·홑벌이 3,700만·맞벌이 5,200만 원)과 최대지급액(단독 180만·홑벌이 310만·맞벌이 360만 원)이 적용됩니다. 여기서 “2027년 9월”은 신청분 기준이지 지급일이 아닙니다. 실제 신청 기간과 지급일은 국세청 공지로 확인해야 합니다.<br /><br />
            <strong>소상공인: 2028년 5월 정기신청분부터</strong><br />
            소상공인은 2028년 5월 정기신청분부터 개정 금액이 적용됩니다. 2027년 3월 반기 신청과 2027년 5월 정기신청은 2026년 귀속분이므로 임금근로자와 소상공인 모두 기존 금액(165/285/330만 원)이 적용됩니다.
          </div>
        </div>
        <p className="note-inline">국세청도 “2027년 9월 신청분부터 달라지는 근로장려금”으로 임금근로자의 개정 적용을 안내하고 있습니다(<a href={sources.nts2027} target="_blank" rel="noopener noreferrer">국세청 2027년 9월 신청분 안내</a>). 2027년 9월 신청분의 실제 신청 기간·지급일과 2028년 5월 정기신청 일정은 2026년 12월 29일 기준 공지 전입니다.</p>

        <h2>재산 기준과 주요 신청 제한</h2>
        <p>재산 요건은 신청자와 가구원의 재산을 합산해 판단합니다. 재산 기준일은 반기 신청이면 소득 발생연도의 전년도 6월 1일, 정기 신청과 6월 정산이면 소득 발생연도 6월 1일이고 부채를 차감하지 않습니다. 재산 합계가 1억 7천만 원 이상 2억 4천만 원 미만이면 산정 장려금의 50%가 지급되며, 2억 4천만 원 이상이면 지급 대상에서 제외됩니다.</p>
        <p>국적, 다른 거주자의 부양자녀 해당 여부, 전문직 사업 등 신청 제외 요건이 있을 수 있습니다. 가구원 범위와 자산별 평가방식도 국세청 규정에 따르므로 <a href={sources.qualifications} target="_blank" rel="noopener noreferrer">국세청 자격·재산 안내</a>에서 확인하십시오. 이 글에서 확인한 재산 기준은 2025년과 2026년 귀속 국세청 안내 기준이며, 2027년 귀속에 재산 요건 변경이 있는지도 국세청 안내로 확인해야 합니다.</p>

        <h2>2027년 신청 일정: 지난 기간과 예정된 일정</h2>
        <p>2026년 12월 29일 기준, 2025년 귀속 정기분과 2026년 상반기분 신청 기간은 끝났습니다. 2026년 상반기분 신청은 9월 1~15일이었고, 국세청 2026년 9월 1일 보도참고자료는 지급 예정일을 12월 17일로 안내했습니다. 같은 기간을 다룬 국세청 반기 제도 안내는 지급 시기를 12월 말로 적고 있어, 실제 지급 여부와 개인별 처리 결과는 홈택스에서 확인해야 합니다.</p>
        <ul className="timeline">
          <li><b>2025년 귀속 정기 신청</b>: 2026년 5월 1일~6월 1일, 신청기간 종료</li>
          <li><b>2025년 귀속 기한 후 신청</b>: 2026년 12월 1일 마감, 신청기간 종료. 국세청은 산정액의 95%를 2027년 1월 15일 지급 예정으로 안내</li>
          <li><b>2026년 상반기 소득분 반기 신청</b>: 2026년 9월 1~15일, 신청기간 종료. 국세청 보도참고자료 기준 지급 예정일 12월 17일(반기 제도 안내는 12월 말)</li>
          <li><b>2026년 하반기 소득분 반기 신청</b>: 2027년 3월 1~15일. 지급 예정은 2027년 6월 말. 2026년 9월 상반기 신청자는 근로소득만 있으면 별도 신청 불필요</li>
          <li><b>2026년 귀속 정기 신청</b>: 2027년 5월 1~31일, 기존 금액(165/285/330만 원) 적용. 지급은 2027년 9월 정기 지급(법정 지급기한 9월 30일)</li>
          <li><b>2026년 귀속 기한 후 신청</b>: 2027년 11월 30일까지, 산정액의 95% 지급</li>
          <li><b>2027년 9월 신청분(임금근로자)</b>: 2027년 귀속 개정 금액 적용. 실제 신청 기간·지급일은 국세청 공지 전</li>
          <li><b>소상공인 2028년 5월 정기신청분</b>: 2027년 귀속 개정 금액 적용</li>
        </ul>
        <p className="note-inline">기한 후 신청은 정기분의 법정 신청기간을 놓친 경우 가능 기간에 신청하면 산정액의 <strong>95%(5% 감액)</strong>를 지급하는 방식입니다. 2025년 귀속분은 2026년 12월 1일 마감됐고, 2026년 귀속분은 2027년 11월 30일까지 기한 후 신청할 수 있다고 국세청이 안내하고 있습니다. 일정은 <a href={sources.notice} target="_blank" rel="noopener noreferrer">국세청 공지</a>에서 다시 확인하십시오.</p>

        <h2>2027년 3월 반기 신청, 2026년 9월에 신청했다면 다시 신청하지 않습니다</h2>
        <p>2026년 귀속 하반기 소득분 반기 신청은 2027년 3월 1~15일이고, 지급 예정은 2027년 6월 말입니다. 반기 신청은 본인과 배우자의 소득이 모두 근로소득뿐인 거주자가 대상입니다. 2026년 9월 1~15일 상반기분을 신청한 경우에는 2027년 3월 하반기분과 2027년 5월 정기분을 별도로 신청할 필요가 없습니다.</p>
        <p>근로소득 외에 사업소득 또는 종교인소득이 함께 있으면 반기 신청 대상이 아니므로 2027년 5월 1~31일 정기 신청 기간에 신청해야 합니다. 사업소득이나 종교인소득이 있는 가구가 2026년 9월에 반기 신청을 했다면 국세청은 정기 신청으로 보아 2027년 9월에 정기 지급합니다.</p>
        <p>2026년 9월 상반기분을 신청하지 못했다면 2027년 3월 1~15일 하반기 신청 또는 2027년 5월 1~31일 정기 신청으로 신청할 수 있고, 이 경우 산정액의 100%를 지급합니다. 두 기간을 모두 놓치면 2027년 11월 30일까지 기한 후 신청할 수 있으며, 이때는 산정액의 95%가 지급됩니다.</p>
        <table className="post-table">
          <thead><tr><th>2026년 9월 상반기 신청</th><th>2027년 3월 1~15일</th><th>2027년 5월 1~31일</th><th>지급과 정산</th></tr></thead>
          <tbody>
            <tr><td><strong>신청함, 근로소득만 있음</strong></td><td>별도 신청 불필요</td><td>정기 신청도 불필요</td><td>2026년 12월 지급액을 빼고 2027년 6월 정산</td></tr>
            <tr><td><strong>신청함, 사업소득 또는 종교인소득 있음</strong></td><td>반기 신청 대상 아님</td><td>5월 1~31일 정기 신청 필요</td><td>2027년 9월 정기 지급</td></tr>
            <tr><td><strong>신청 안 함, 근로소득만 있음</strong></td><td>3월 1~15일 하반기 신청 가능</td><td>5월 1~31일 정기 신청 가능</td><td>3월 신청은 2027년 6월 말, 5월 신청은 2027년 9월 정기 지급. 둘 다 산정액 100%</td></tr>
            <tr><td><strong>신청 안 함, 사업소득 또는 종교인소득 있음</strong></td><td>반기 신청 대상 아님</td><td>5월 1~31일 정기 신청 필요</td><td>2027년 9월 정기 지급</td></tr>
            <tr><td><strong>3월과 5월 모두 놓침</strong></td><td>해당 없음</td><td>해당 없음</td><td>2027년 11월 30일까지 기한 후 신청, 산정액 95%</td></tr>
          </tbody>
        </table>
        <p className="note-inline">상반기분 근로장려금은 연간 예상산정액의 35%를 2026년 12월에 지급하고, 2027년 6월에 정산(연간 산정액에서 12월 지급액을 뺀 금액)합니다. 지급액이 15만 원 미만이거나 환수가 예상되면 12월에 지급하지 않고 2027년 6월 심사 후 지급액을 결정합니다. 2026년 상반기 급여를 연간으로 환산해 상반기 지급액을 계산하고, 6월 정산은 2026년 연간 소득 자료로 정기분과 같은 기준에서 산정하므로 반기 신청과 정기 신청의 최종 지급액은 같습니다. 세부 대상과 지급률은 <a href={sources.halfYear} target="_blank" rel="noopener noreferrer">국세청 반기 신청 안내</a>와 <a href={sources.notice} target="_blank" rel="noopener noreferrer">2026년 9월 1일 국세청 보도참고자료</a>를 확인하십시오.</p>

        <h2>2027년 3월 신청과 6월 정산은 기준연도가 다릅니다</h2>
        <p>2027년 3월 반기 신청은 2026년 귀속분입니다. 국세청 문답에 따르면 2026년 귀속 반기 신청은 소득 발생연도의 전년도인 2025년 기준으로 가구원, 소득, 재산 요건을 판정하고, 2027년 6월 정산은 소득 발생연도인 2026년 기준으로 장려금을 산정합니다. 정산 기준은 정기분과 같습니다.</p>
        <table className="post-table">
          <thead><tr><th>구분</th><th>2026년 귀속 반기 신청 (2026년 9월, 2027년 3월)</th><th>2026년 귀속 반기 정산 (2027년 6월)</th></tr></thead>
          <tbody>
            <tr><td><strong>총소득 기준</strong></td><td>2025년 귀속 소득</td><td>2026년 귀속 소득</td></tr>
            <tr><td><strong>재산 기준일</strong></td><td>2025년 6월 1일</td><td>2026년 6월 1일</td></tr>
            <tr><td><strong>가구원 기준일</strong></td><td>2025년 12월 31일</td><td>2026년 12월 31일</td></tr>
          </tbody>
        </table>
        <p>2027년 3월 신청과 2027년 6월 정산은 모두 2026년 귀속분이므로 2027년 귀속 개정 금액을 적용하지 않습니다. 2027년 3월 신청과 6월 정산에는 2026년 귀속 기준인 소득요건(단독 2,200만, 홑벌이 3,200만, 맞벌이 4,400만 원)과 최대지급액(단독 165만, 홑벌이 285만, 맞벌이 330만 원)이 쓰입니다. 2027년 1월 1일 이후 개시하는 과세기간에 적용되는 개정 금액은 2027년 9월 신청분부터 적용됩니다.</p>
        <p className="note-inline">2027년 6월 정산에서는 2026년 12월에 지급한 금액을 빼고 2026년 자료로 다시 산정하므로, 정산 결과에 따라 차액을 더 받거나 환수될 수 있습니다. 국세청은 환수를 줄이기 위해 상반기에 연간 예상산정액의 35%만 지급한다고 안내합니다. 2027년 3월 신청과 5월 정기 신청의 일정과 기준연도는 <a href={sources.schedule} target="_blank" rel="noopener noreferrer">국세청 신청기간 및 방법</a>과 <a href={sources.notice} target="_blank" rel="noopener noreferrer">국세청 신청 안내 문답</a>에서 확인하십시오.</p>

        <h2>신청과 개인별 심사 결과 확인</h2>
        <p>홈택스 또는 손택스에서 신청 안내 및 본인 자료를 확인할 수 있습니다. 안내문을 받지 못했더라도 신청 자격이 있다고 판단되면 직접 신청할 수 있는 경우가 있으나, 자격 판단과 지급액 산정은 국세청의 자료 확인과 심사를 거칩니다. 신청 화면의 최신 단계는 <a href="https://www.hometax.go.kr" target="_blank" rel="noopener noreferrer">국세청 홈택스</a>를 이용하고, 상담은 국세청 126으로 문의하십시오.</p>

        <section className="worked-example">
        <h2>산정액 100만 원을 가정하면, 재산과 기한에 따라 지급액이 이렇게 달라집니다</h2>
        <p>근로장려금은 총소득·재산·가구유형으로 산정한 뒤 감액이나 제외를 적용합니다. 아래는 산정 장려금이 100만 원이라고 가정해 제도 규칙만 적용한 계산으로, 실제 산정액을 예측한 값이 아닙니다. 이 감액 규칙은 2027년 귀속에도 같은 구조로 적용됩니다.</p>
        <div className="we-scroll">
          <table className="post-table we-table">
            <thead><tr><th>구분</th><th>적용 규칙</th><th>금액</th></tr></thead>
            <tbody>
              <tr><td>재산 1억 7천만 원 미만</td><td>100만 × 100%</td><td className="we-amount">1,000,000원</td></tr>
              <tr><td>재산 1억 7천만~2억 4천만 원</td><td>100만 × 50%</td><td className="we-amount">500,000원</td></tr>
              <tr><td>재산 2억 4천만 원 이상</td><td>지급 대상 제외</td><td className="we-amount">0원</td></tr>
              <tr><td>기한 후 신청</td><td>100만 × 95%</td><td className="we-amount">950,000원</td></tr>
              <tr className="we-total"><td colSpan={2}><strong>재산 1억 8천만 원일 때 줄어드는 금액</strong></td><td className="we-amount"><strong>500,000원</strong></td></tr>
            </tbody>
          </table>
        </div>
        <p className="note-inline">재산 1억 8천만 원이면 산정액이 100만 원이어도 50만 원만 받고, 2억 4천만 원을 넘으면 산정액과 관계없이 받지 못합니다. 재산 기준일은 반기 신청이면 소득 발생연도의 전년도 6월 1일, 정기 신청과 6월 정산이면 소득 발생연도 6월 1일이고 부채는 차감하지 않습니다. 기한 후 신청 감액 5%는 재산 감액과 별도 규정이므로 둘 다 해당되면 국세청 안내로 최종 지급액을 확인해야 합니다. 연말정산으로 돌려받는 세금은 <a href="/blog/year-end-tax">연말정산 공제 안내</a>에서 확인할 수 있습니다.</p>
        </section>

        <h2>근로장려금, 신청 전에 많이 묻는 4가지</h2>
        {faqItems.map((f) => (
          <p key={f.n}><strong>{`${f.n}. ${f.q}`}</strong><br />{`A${f.n.slice(1)}. ${f.a}`}</p>
        ))}

        <section>
          <h2>근로장려금과 함께 확인할 제도</h2>
          <div className="rel-cards">
            <a className="rel-card" href="/blog/year-end-tax"><strong className="rel-card-title">연말정산: 13월의 월급 원리와 주요 공제</strong><span className="rel-card-why">연말정산 환급과 근로장려금은 같은 국세청 제도이지만 신청과 계산 방식이 다릅니다.</span></a>
            <a className="rel-card" href="/blog/salary-calculator"><strong className="rel-card-title">2027 연봉 실수령액 계산기: 4대보험·세금</strong><span className="rel-card-why">총소득 기준을 판단할 때 월급에서 실제로 빠지는 금액을 함께 확인할 수 있습니다.</span></a>
            <a className="rel-card" href="/blog/basic-pension-deduction"><strong className="rel-card-title">기초연금 소득인정액: 근로소득·재산 공제</strong><span className="rel-card-why">근로소득을 공제하는 방식이 제도마다 어떻게 다른지 비교해 볼 수 있습니다.</span></a>
            <a className="rel-card" href="/blog/2027-january-paystub"><strong className="rel-card-title">2027년 1월 월급명세서: 국민연금 10%·장기요양 0.9994%, 얼마 더 빠지나</strong><span className="rel-card-why">근로소득이 있는 직장인의 2027년 1월 급여에서 국민연금·건강보험료가 얼마나 더 빠지는지 확인할 수 있습니다.</span></a>
            <a className="rel-card" href="/blog/2026-year-end-tax-refund-timing"><strong className="rel-card-title">2026년 귀속 연말정산 환급, 언제 들어오나</strong><span className="rel-card-why">연말정산 환급금은 회사가 3월 10일까지 환급신청을 하고, 근로장려금은 본인이 신청 기간에 신청하는 별도 제도입니다.</span></a>
          </div>
        </section>

        <div className="bridge-box">
          <h3>공식 기준과 개인별 결과 확인</h3>
          <p><a href={sources.qualifications} target="_blank" rel="noopener noreferrer">국세청 신청자격 안내</a>와 <a href={sources.review} target="_blank" rel="noopener noreferrer">심사·지급 안내</a>, <a href={sources.halfYear} target="_blank" rel="noopener noreferrer">반기 신청·지급제도</a>, <a href={sources.reform} target="_blank" rel="noopener noreferrer">기획재정부 2026년 세법개정 보도자료</a>를 확인하고, 본인 신청 여부와 결과는 홈택스에서 조회하십시오.</p>
        </div>

        <details className="post-changelog">
          <summary>이 글을 고친 기록</summary>
          <ul>
            <li><b>2026-12-23</b>: 2025년 귀속 기한 후 신청 마감과 2026년 상반기분 지급 예정일을 국세청 공지 기준으로 다시 확인했습니다.</li>
            <li><b>2026-12-24</b>: 산정액 100만 원 가정으로 재산·기한 감액을 계산하는 예시, 관련 글, 구조화 데이터를 보강했습니다.</li>
            <li><b>2026-12-24</b>: 청년 자산형성 상품을 정리한 2027년 청년미래적금 3차 모집 글로 가는 문맥 링크를 추가했습니다.</li>
            <li><b>2026-12-24</b>: 2026년 세법개정에 따른 2027년 귀속 소득요건(2,600/3,700/5,200만 원)과 최대지급액(180/310/360만 원) 비교표를 추가하고, 임금근로자(2027년 9월 신청분)·소상공인(2028년 5월 정기신청분) 적용 시점을 구분했습니다. 제목을 2027 기준으로 갱신했습니다.</li>
            <li><b>2026-12-24</b>: 화면에 없던 FAQPage 마크업을 화면 FAQ 4개(2027년 9월 신청분 문답 포함)와 같은 문답으로 맞췄습니다. Google FAQ 리치 결과는 2026년에 종료되었습니다.</li>
            <li><b>2026-12-29</b>: 2027년 3월 반기 신청 경로(2026년 9월 상반기 신청자는 3월과 5월 별도 신청 불필요, 사업소득 또는 종교인소득이 있으면 2027년 5월 1~31일 정기 신청)와 2027년 6월 정산의 기준연도(신청은 2025년, 정산은 2026년 자료)를 국세청 신청 안내와 문답 기준으로 보강했습니다. 재산 기준일을 반기 신청과 정기 신청으로 구분해 바로잡았습니다.</li>
            <li><b>2026-12-29</b>: 2026년 귀속 정기 신청 기간을 2027년 5월 1~31일, 기한 후 신청을 2027년 11월 30일까지로 국세청 문답 기준으로 갱신하고, 2026년 상반기분 지급 예정일이 보도참고자료(12월 17일)와 반기 제도 안내(12월 말)에서 다르게 표기된 점을 밝혔습니다.</li>
          </ul>
        </details>

        <div className="eeat-byline">
          <strong>자료 범위</strong>
          <p>이 페이지는 국세청 공개자료, 기획재정부 2026년 세법개정 자료와 법령을 요약한 일반 정보입니다. 개인 작성자·세무 검토자 정보는 확인할 수 없습니다. 일정·지급액·자격은 귀속연도와 개인 자료에 따라 달라질 수 있으며, 2027년 9월 신청분의 실제 신청 기간·지급일은 2026년 12월 29일 기준 국세청 공지 전입니다. <a href={sources.notice} target="_blank" rel="noopener noreferrer">국세청 일정 공지</a>, <a href={sources.halfYear} target="_blank" rel="noopener noreferrer">반기 신청·지급제도</a>, <a href={sources.schedule} target="_blank" rel="noopener noreferrer">신청기간 및 방법</a>, <a href={sources.qualifications} target="_blank" rel="noopener noreferrer">신청자격</a>, <a href={sources.review} target="_blank" rel="noopener noreferrer">심사·지급</a>, <a href={sources.reform} target="_blank" rel="noopener noreferrer">기재부 2026년 세법개정 보도자료</a>, <a href={sources.detail} target="_blank" rel="noopener noreferrer">세법개정안 상세자료</a>, <a href={sources.nts2027} target="_blank" rel="noopener noreferrer">국세청 2027년 9월 신청분 안내</a>.</p>
        </div>

        <SeriesRelated slug="work-incentive" />
      </article>
    </>
  );
}
