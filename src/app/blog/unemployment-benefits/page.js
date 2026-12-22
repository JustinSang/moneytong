import GroundedArticle from '../../_components/GroundedArticle';

export const metadata = {
  title: '2026 구직급여(실업급여) 금액·수급요건·신청 방법',
  description:
    '2026년 이직자 구직급여 상·하한액, 소정근로시간별 하한액, 일반 근로자 수급요건·수급기간과 고용24 신청 경로를 공식 자료로 안내합니다.',
};

const sources = {
  guide: 'https://www.moel.go.kr/common/downloadFile.do?file_seq=20260201644&bbs_seq=20260200945&bbs_id=23&file_ext=pdf',
  hourly: 'https://1350.moel.go.kr/rtmview.do?id=1000324861',
  law: 'https://law.go.kr/LSW/lsLinkCommonInfo.do?lsJoLnkSeq=1024725807',
  ei: 'https://eiac.ei.go.kr/ei/m/pf/MOW-PF-00-176-C.html',
  work24: 'https://www.work24.go.kr',
};

const model = {
  title: '2026 구직급여(실업급여), 금액·수급요건·신청 방법',
  postMeta: '2026-08-05 · 머니통',
  articleType: 'guide',
  slug: 'unemployment-benefits',
  lastModified: '2026-12-23',
  hero: {
    tag: '2026 구직급여(실업급여)',
    big: '수급액과 기간은<br /><em>이직 사유·가입기간·근로시간에 따라 달라집니다</em>',
    sub: '일반 근로자 기준 · 소정근로시간별 하한액 · 고용24 공식 신청 경로',
  },
  summary: {
    heading: '2026년 이직자 기준 요약',
    items: [
      '<b>하루 지급액</b> — 일반 근로자의 법정 산정액은 평균임금의 60%를 바탕으로 하되 상·하한액이 적용됩니다. 2026년 상한은 68,100원, 하한은 8시간 기준 66,048원입니다.',
      '<b>수급요건</b> — 일반 근로자는 이직 전 18개월 중 피보험단위기간 180일 이상 등 법정 조건과 재취업활동 요건을 충족해야 합니다.',
      '<b>신청·수급기간</b> — 이직 다음 날부터 12개월의 수급기간이 적용됩니다. 이직 후 지체하지 말고 고용24와 관할 고용센터 안내를 확인하세요.',
    ],
  },
  intro:
    '구직급여(실업급여)는 모든 이직자가 자동으로 받는 급여가 아닙니다. 이직 사유, 고용보험 가입기간, 근로능력·의사, 재취업활동 등 법정 요건을 고용센터가 심사합니다. 아래 금액은 2026년 이직자 기준의 일반 근로자 안내이며, 예술인·노무제공자 등 다른 적용 유형에는 별도 기준이 있을 수 있습니다. <a href="' + sources.guide + '" target="_blank" rel="noopener noreferrer">고용노동부 2026 안내</a> 및 <a href="' + sources.law + '" target="_blank" rel="noopener noreferrer">고용보험법</a>을 확인하십시오.',
  sections: [
    {
      h2: '일반 근로자 수급요건 확인',
      prose: '일반적인 근로자 구직급여는 이직 전 18개월 동안 피보험단위기간이 통산 180일 이상인지, 이직 사유가 수급 제한 사유에 해당하는지, 근로 의사·능력이 있고 재취업활동을 하는지 등을 심사합니다. 자발적 이직도 법에서 정한 정당한 사유가 인정되면 예외가 될 수 있습니다. 65세 이후 새로 고용된 경우와 65세 전에 피보험자격을 유지하다 계속 고용된 경우는 적용이 다를 수 있어 단순히 “65세 미만”만으로 판단하지 마세요. <a href="' + sources.ei + '" target="_blank" rel="noopener noreferrer">고용보험 공식 수급 안내</a>.',
      visual: {
        type: 'self-check',
        heading: '신청 전 확인할 항목',
        lead: '아래 항목은 기본 점검용이며, 최종 판단은 고용센터가 합니다.',
        items: [
          '이직 전 피보험단위기간과 적용되는 기준 기간을 확인한다',
          '이직 사유와 이직확인서에 기재된 내용을 확인한다',
          '근로 의사·능력 및 실업인정에 필요한 재취업활동 요건을 확인한다',
          '65세 전후 계속고용 여부와 적용되는 고용보험 유형을 확인한다',
        ],
        verdict: '→ 자가점검만으로 자격을 확정할 수 없습니다. 고용24에서 절차를 확인하고 관할 고용센터에 문의하세요.',
      },
      note: '단시간·일용근로자, 예술인·노무제공자 등은 적용되는 피보험기간·급여산식이 다를 수 있습니다. 해당 유형의 안내를 별도로 확인하십시오.',
    },
    {
      h2: '2026년 1일 지급액과 소정근로시간별 하한',
      prose: '일반 근로자의 구직급여 일액은 법정 기준에 따른 평균임금의 60%를 토대로 계산하고, 이직일에 적용되는 상·하한액 범위에서 정합니다. 2026년 이직자의 1일 상한액은 68,100원입니다. 하한액 66,048원은 1일 소정근로시간이 8시간인 경우의 금액이며, 소정근로시간이 짧으면 하한액도 달라집니다. <a href="' + sources.hourly + '" target="_blank" rel="noopener noreferrer">고용노동부 고객상담센터의 시간별 하한액</a> 및 <a href="' + sources.guide + '" target="_blank" rel="noopener noreferrer">고용노동부 안내</a>를 참고하세요.',
      visual: {
        type: 'table',
        head: ['1일 소정근로시간', '2026년 1일 하한액'],
        rows: [
          ['1시간', '8,256원'],
          ['4시간', '33,024원'],
          ['8시간', '<strong>66,048원</strong>'],
        ],
      },
      note: '하루 급여는 실제 평균임금 산정 기준 및 이직일, 근로시간 등 개인별 자료에 따라 달라집니다. 이 표만으로 본인의 지급액을 확정할 수 없습니다.',
    },
    {
      h2: '예상액 계산기 — 8시간 근로자 참고용',
      prose: '아래 계산기는 기존 화면 형식을 유지한 단순 참고 도구입니다. 소정근로시간을 입력할 수 없으므로 하한 66,048원은 2026년 8시간 근로 기준에 한해 적용됩니다. 1~7시간 근로자, 다른 고용보험 유형, 복잡한 임금·이직 사례에는 적합하지 않을 수 있습니다. 개인별 계산은 <a href="' + sources.ei + '" target="_blank" rel="noopener noreferrer">고용보험 공식 모의계산</a>에서 확인하십시오.',
      visual: {
        type: 'calculator',
        config: {
          baseLabel: '퇴직 전 1일 평균임금(원)',
          basePlaceholder: '예: 100000',
          rate: 0.6,
          min: 66048,
          max: 68100,
          countLabel: '예상 소정급여일수',
          countUnit: '일',
          countOptions: [
            { v: 120, label: '120일 (일반 근로자 최소)' },
            { v: 150, label: '150일' },
            { v: 180, label: '180일' },
            { v: 210, label: '210일' },
            { v: 240, label: '240일' },
            { v: 270, label: '270일 (일반 근로자 최대)' },
          ],
          dailyLabel: '1일 지급액(8시간 근로 기준 참고)',
          button: '예상 수령액 계산',
          idle: '평균임금과 예상 일수를 입력하면 참고용 예상액을 계산합니다.',
          note: '※ 2026년 이직자, 일반 근로자, 1일 소정근로시간 8시간을 가정한 단순 참고 계산입니다. 실제 수급액·일수는 고용센터 심사와 개인별 자료에 따라 달라집니다.',
        },
      },
    },
    {
      h2: '소정급여일수와 수급기간은 서로 다릅니다',
      prose: '일반 근로자의 소정급여일수는 연령과 피보험기간 등에 따라 120~270일 범위에서 정해집니다. 이직 다음 날부터 적용되는 12개월의 수급기간 안에서 실업인정과 지급 절차를 진행해야 합니다. 소정급여일수가 남아 있더라도 수급기간 만료 이후까지 지급이 이어지는 것은 아니므로, 이직 후 절차를 미루지 말고 고용센터에 확인하십시오. <a href="' + sources.ei + '" target="_blank" rel="noopener noreferrer">고용보험 공식 신청 안내</a>.',
      visual: {
        type: 'bars',
        rows: [
          { label: '일반 근로자 최소', value: '120일', width: '44%' },
          { label: '일반 근로자 최대', value: '270일', width: '100%' },
        ],
      },
      note: '정확한 소정급여일수는 연령·가입기간과 적용 유형에 따라 달라집니다. 공식 모의계산과 고용센터 심사로 확인하세요.',
    },
    {
      h2: '고용24에서 신청 절차 확인',
      prose: '현재 구직신청은 고용24를 이용합니다. 기존 워크넷 주소 안내만으로 최신 신청 절차를 설명하지 않도록 하세요. 온라인 교육, 수급자격 인정 신청, 실업인정 및 재취업활동 신고 등 단계별 요건과 방문 필요 여부는 신청자의 상황에 따라 달라질 수 있습니다.',
      visual: {
        type: 'steps',
        steps: [
          '<a href="' + sources.work24 + '" target="_blank" rel="noopener noreferrer"><strong>고용24에서 구직신청</strong></a> 및 구직급여 관련 최신 안내 확인',
          '수급자격 신청 전 온라인 교육·필요서류·신청 경로 확인',
          '관할 고용센터의 수급자격 심사 및 실업인정 절차에 따르고, 재취업활동을 사실대로 신고',
        ],
      },
      note: '이직일 다음 날부터 12개월의 수급기간이 적용됩니다. 개인별 적용일과 접수 절차는 <a href="' + sources.ei + '" target="_blank" rel="noopener noreferrer">고용보험 공식 안내</a> 또는 관할 고용센터에서 확인하십시오.',
    },
    {
      h2: '소득·취업 사실은 정확히 신고',
      prose: '구직급여 수급 중 취업, 근로, 소득 등 신고 대상 사실이 발생하면 고용센터의 안내에 따라 정확히 신고해야 합니다. 미신고·허위신고의 결과는 사실관계와 법령 적용에 따라 달라지므로 구체적인 처분을 이 페이지에서 단정하지 않습니다. <a href="' + sources.law + '" target="_blank" rel="noopener noreferrer">현행 고용보험법</a>과 공단 안내를 확인하십시오.',
      visual: {
        type: 'callout',
        tone: 'warn',
        icon: '!',
        body: '수급 중 취업·소득 등 변동 사항이 있으면 실업인정 과정에서 고용센터 지침에 따라 신고하세요. 본인 사례는 관할 고용센터에 문의하십시오.',
      },
    },
  ],
  faq: [
    { q: 'Q1. 자발적으로 퇴사해도 구직급여를 받을 수 있나요?', a: '원칙과 예외는 이직 사유 및 구체적인 사실에 따라 달라집니다. 정당한 사유가 법령상 인정되는지 고용센터가 심사하므로 개인 상황을 상담하십시오.' },
    { q: 'Q2. 66,048원이 모든 신청자의 하루 하한액인가요?', a: '아닙니다. 2026년 이직자 중 1일 소정근로시간이 8시간인 경우의 하한액입니다. 근로시간이 짧으면 그에 따라 하한액이 낮아집니다.' },
    { q: 'Q3. 신청을 미루면 어떻게 되나요?', a: '이직 다음 날부터 12개월의 수급기간이 적용되므로, 수급자격 신청과 실업인정 절차를 가능한 한 이직 후 지체하지 말고 확인해야 합니다. 개인별 수급기간은 고용센터에 문의하십시오.' },
    { q: 'Q4. 65세가 넘으면 받을 수 없나요?', a: '나이만으로 일괄 판단할 수 없습니다. 65세 이후 처음 고용된 경우와 65세 전에 피보험자격을 유지한 채 계속 고용된 경우 등 적용이 다를 수 있습니다. 고용보험 공식 안내와 고용센터에서 확인하세요.' },
  ],
  related: {
    type: 'related',
    items: [
      { label: '고용24 구직급여 신청 안내', href: 'https://www.work24.go.kr' },
      { label: '고용보험 구직급여 공식 안내', href: 'https://eiac.ei.go.kr/ei/m/pf/MOW-PF-00-176-C.html' },
      { label: '고용노동부 상담센터 1350 — 시간별 하한액 안내', href: 'https://1350.moel.go.kr/rtmview.do?id=1000324861' },
    ],
  },
  bridge: {
    heading: '공식 자료로 자격·금액 확인',
    body: '이 페이지의 계산기와 체크 항목은 심사 결과를 보장하지 않습니다. <a href="' + sources.ei + '" target="_blank" rel="noopener noreferrer">고용보험 안내</a>, <a href="' + sources.work24 + '" target="_blank" rel="noopener noreferrer">고용24</a>, 또는 고용노동부 고객상담센터 1350에서 확인하십시오.',
  },
  byline:
    '이 글은 고용노동부·고용보험·현행 법령의 일반 안내를 요약한 자료입니다. 개인 작성자·전문 검토자 정보는 이 페이지에서 확인할 수 없습니다. 금액은 2026년 이직자 기준이며 일반 근로자와 다른 적용 유형은 별도 규정이 있을 수 있습니다. <a href="' + sources.guide + '" target="_blank" rel="noopener noreferrer">고용노동부 안내</a> · <a href="' + sources.hourly + '" target="_blank" rel="noopener noreferrer">시간별 하한액</a> · <a href="' + sources.law + '" target="_blank" rel="noopener noreferrer">고용보험법</a>.',
};

export default function UnemploymentBenefitsPage() {
  return <GroundedArticle model={model} />;
}
