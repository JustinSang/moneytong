// 2027년 변경 총정리 허브 데이터.
// 모든 수치와 날짜는 머니통이 2026년 12월 30일까지 공개한 글에서 확인한 값만 옮겼다.
// 새 사실을 여기서 만들지 않고, 항목마다 근거 글(href)을 붙인다.
export const BASIS_DATE = '2026-12-30';

export const PAGE_TITLE = '2027년 달라지는 것 총정리: 세금·4대보험·연금·복지 한 장 정리';

export const PAGE_DESCRIPTION =
  '2027년 1월 1일부터 달라지는 국민연금 10%, 건강보험 7.19% 동결, 최저임금 10,700원, 외래진료 300회 본인부담, 청년 IRP, 생산적금융 ISA, 종합부동산세를 한 장에 정리했습니다. 확정 시행과 발표안을 구분하고 월별 일정과 근거 글을 붙였습니다.';

// 2027년 1월 1일 시행이 확인된 항목. 법률 공포·시행령 개정·고시로 시행일이 정해진 것만 넣는다.
export const CONFIRMED_ROWS = [
  {
    item: '국민연금 보험료율',
    now: '10%(근로자 5.0%, 사업주 5.0%)',
    change: '2026년 9.5%(근로자 4.75%)에서 인상',
    href: '/blog/2027-four-major-insurance-rates',
    label: '2027년 4대보험료 총정리',
  },
  {
    item: '건강보험료율',
    now: '7.19% 동결(근로자 3.595%)',
    change: '2026년과 같은 7.19%',
    href: '/blog/2027-health-insurance-rate',
    label: '2027년 건강보험료율',
  },
  {
    item: '장기요양보험료',
    now: '건강보험료 대비 13.90%, 소득 대비 0.9994%',
    change: '2026년 13.14%, 0.9448%에서 인상',
    href: '/blog/2027-health-insurance-rate',
    label: '2027년 건강보험료율',
  },
  {
    item: '고용보험 실업급여',
    now: '2.0%(노사 각 1.0%)',
    change: '2026년 1.8%(노사 각 0.9%)에서 인상',
    href: '/blog/2027-four-major-insurance-rates',
    label: '2027년 4대보험료 총정리',
  },
  {
    item: '고용보험 가입기준',
    now: '월 보수 80만 원 이상',
    change: '월 60시간 이상 기준에서 변경',
    href: '/blog/2027-employment-insurance-80man',
    label: '2027년 고용보험 가입기준 개편',
  },
  {
    item: '구직급여 하한·상한',
    now: '하한 68,480원, 상한은 하한의 103%(약 70,534원)',
    change: '2027년 1월 1일 이후 이직자부터 적용',
    href: '/blog/unemployment-benefits',
    label: '2027 구직급여',
  },
  {
    item: '최저임금',
    now: '시간급 10,700원, 월 2,236,300원(209시간)',
    change: '2026년 10,320원에서 380원(3.7%) 인상',
    href: '/blog/2027-minimum-wage',
    label: '2027년 최저임금',
  },
  {
    item: '외래진료 본인부담',
    now: '연 300회 초과(301회째부터) 요양급여비용 90%',
    change: '종전 365회 초과 기준에서 강화',
    href: '/blog/2027-health-outpatient-300',
    label: '2027년 외래진료 300회',
  },
  {
    item: '청년 IRP 세액공제',
    now: '15%(지방소득세 포함 16.5%), 2027년 납입분부터',
    change: '총급여 5,500만 원 초과 청년은 12%(13.2%)에서 인상',
    href: '/blog/2027-youth-irp-16-5',
    label: '2027년 청년 IRP 16.5%',
  },
  {
    item: '생산적금융 ISA',
    now: '2027년 1월 1일 시행, 이자·배당 2억 원 비과세, 연 2,000만 원 한도',
    change: '신설(조세특례제한법 제22152호)',
    href: '/blog/2027-productive-finance-isa',
    label: '생산적금융 ISA',
  },
  {
    item: '종합부동산세',
    now: '실거주 1세대 1주택 기본공제 14억 원, 2027년 6월 1일 과세기준일부터',
    change: '2026년 12억 원에서 확대',
    href: '/blog/2027-comprehensive-property-tax',
    label: '2027년 종합부동산세 총정리',
  },
  {
    item: '기준 중위소득',
    now: '6.70% 인상, 생계급여 1인 875,533원·4인 2,217,563원',
    change: '2026년 1인 820,556원·4인 2,078,316원에서 인상',
    href: '/blog/2027-median-income-livelihood',
    label: '2027년 기준 중위소득과 생계급여',
  },
  {
    item: '소득세법·조세특례제한법',
    now: '법률 제22151호·제22152호, 2026년 12월 22일 공포, 2027년 1월 1일 시행',
    change: '가상자산 소득 과세는 2029년 1월 1일로 2년 유예',
    href: '/blog/2027-january-changes',
    label: '2027년 1월부터 달라지는 것',
  },
  {
    item: '인적용역 사업소득 원천징수세율',
    now: '2%(지방소득세 포함 2.2%), 2027년 1월 1일 지급분부터',
    change: '2026년 지급분 3%(3.3%)에서 인하, 의료보건 용역과 보험모집인 등은 3% 유지',
    href: '/blog/2027-freelancer-3-3-withholding',
    label: '2027년 프리랜서 원천징수와 종합소득세',
  },
  {
    item: '노인 치과 임플란트와 청소년 복합레진',
    now: '2027년 1월 1일부터 치아가 없는 65세 이상도 임플란트 평생 2개, 레진은 13세까지',
    change: '기존에는 부분무치악만 임플란트 지원, 레진은 12세까지',
    href: '/blog/2027-dental-implant-denture-coverage',
    label: '2027년 치과 건강보험',
  },
  {
    item: '2027년 출생아 아이맞이지원금과 아동기본수당',
    now: '2027년 1월 1일 출생아부터 첫째 1,000만 원, 아동기본수당 월 20만 원, 7월 시행',
    change: '기존 첫만남이용권·부모급여·아동수당 월 10만 원을 통합, 2026년생 이하는 종전 제도',
    href: '/blog/2027-child-benefit-first-1000man',
    label: '2027년 아이맞이지원금과 아동기본수당',
  },
  {
    item: '2027년 설 지자체 민생지원금',
    now: '정읍 30만 원 등 6개 지역 공고, 신청은 1월 11일부터 4월 2일까지',
    change: '지자체 자체 예산 사업, 전국민 지급 아님, 지역별 기준일과 사용 기한이 다름',
    href: '/blog/2027-seollal-local-subsidy',
    label: '2027년 설 지자체 민생지원금',
  },
  {
    item: '2027년 국가건강검진 대상과 흉부 X선·의료급여 검진',
    now: '홀수년도 출생자 기본 대상, 2027년 검진분부터 흉부 X선 50세 이상, 66세 이상 의료급여 12개 항목',
    change: '흉부 X선은 20세 이상에서 50세 이상으로, 20~49세는 고위험 직업군 70개 직종만 유지, 의료급여는 7개에서 12개 항목',
    href: '/blog/2027-national-health-screening',
    label: '2027년 국가건강검진 대상과 달라지는 점',
  },
  {
    item: '수송용 유류세 인하 2027년 1월 31일 종료',
    now: '휘발유 15%(ℓ당 122원), 경유와 부탄 25%(145원, 51원) 인하가 2027년 1월 31일까지 적용',
    change: '2026년 11월 11일 두 달 연장. 2027년 2월 이후 세율은 발표 전이고, 끝나면 ℓ당 휘발유 122원, 경유 145원, 부탄 51원 인상',
    href: '/blog/2027-fuel-tax-cut-end',
    label: '유류세 인하 2027년 1월 31일 종료',
  },
  {
    item: '2027년 국민취업지원제도 구직촉진수당 65만 원과 청년첫취업지원제도',
    now: '2027년 1월부터 월 60만 원에서 65만 원, 청년첫취업지원제도 신설',
    change: '최대 6개월 390만 원, Ⅰ유형 중위소득 60%와 재산 4억 원, 세부 기준은 발표 전',
    href: '/blog/2027-national-employment-support',
    label: '2027년 국민취업지원제도 구직촉진수당 65만 원',
  },
  {
    item: '서울 주택용 도시가스 22.5268원과 2027년 1월 감면·캐시백',
    now: '서울 주택용 MJ당 22.5268원, 기본요금 월 1,250원. 2027년 1월 도매 주택용 20.8495원 동결, 1월 소매요금표는 확인 필요',
    change: '도시가스 경감 월 최대 148,000원이 2027년 11월 30일까지, K-가스캐시백 가입 2027년 3월 31일까지, 서울 하수도 480원에서 560원',
    href: '/blog/2027-january-gas-heating-bill',
    label: '2027년 1월 도시가스·난방비 요금과 감면·캐시백',
  },
  {
    item: '복지급여 신청주의 개선, 아동수당 신청 절차 폐지',
    now: '2027년 1월 21일부터 아동수당, 부모급여, 첫만남이용권 신청 없이 출생한 달부터 지급. 기초연금과 장애인연금은 신청 간주',
    change: '기존에는 신청한 달부터 지급하고 60일이 지나면 출생월부터 신청월 전월까지 소급 불가, 1월 1~20일 출생아는 60일 내 직접 신청',
    href: '/blog/2027-benefit-auto-payment',
    label: '2027년 1월 21일 복지급여 신청 절차 폐지와 자동 지급',
  },
  {
    item: '2027년 전기차 보조금 43만 대와 개소세 200만 원, 취득세 90만 원',
    now: '2026년 개소세 300만 원, 취득세 140만 원, 보조금 물량 30만 대. 2027년 1월 1일부터 개소세 한도 200만 원, 하이브리드차 감면 종료',
    change: '보조금 예산 2조 1,403억 원에 물량 43만 대, 세제 혜택은 6,000만 원 차 기준 569만 원에서 376만 원으로 193만 원 감소. 취득세 90만 원은 12월 31일 공포가 확인돼야 적용',
    href: '/blog/2027-ev-subsidy-tax',
    label: '2027년 전기차 보조금과 개소세·취득세 감면',
  },
  {
    item: '2027년 실업급여(구직급여)와 국민취업지원제도 비교',
    now: '2026년 구직급여 하한 66,048원, 상한 68,100원, 국민취업지원제도 Ⅰ유형 구직촉진수당 월 60만 원',
    change: '2027년 1월 1일 이후 이직자는 하한 68,480원이고 상한은 하한의 103%로 연동(계산값 70,534원). 구직촉진수당은 월 65만 원으로 오르고 청년첫취업지원제도가 신설',
    href: '/blog/2027-unemployment-vs-national-employment',
    label: '2027년 실업급여와 국민취업지원제도 비교',
  },
];

// 주제별 대표 글. 제목·요약·날짜는 site.js(ALL_POSTS)와 series.js(POST_DATES)에서 그대로 가져온다.
export const TOPIC_GROUPS = [
  {
    id: 'tax',
    title: '세금·연말정산',
    desc: '2027년 귀속 연말정산 변경점과 2026년 귀속 정산 일정, 발표 단계인 과세표준·식대 개편까지 모았습니다.',
    slugs: [
      '2027-year-end-tax-changes',
      '2027-year-end-tax-personal-deduction',
      '2027-freelancer-3-3-withholding',
      '2026-year-end-tax-changes',
      '2027-year-end-tax-simplified-service',
      '2027-december-13th-salary-2028-paystub',
      '2027-income-tax-bracket-meal-allowance-proposal',
    ],
  },
  {
    id: 'insurance',
    title: '4대보험·급여',
    desc: '2027년 1월 급여명세서에서 달라지는 요율과 가입기준, 최저임금과 4월 정산을 정리했습니다.',
    slugs: [
      '2027-four-major-insurance-rates',
      '2027-january-paystub',
      '2027-health-insurance-rate',
      '2027-employment-insurance-80man',
      'unemployment-benefits',
      '2027-minimum-wage',
    ],
  },
  {
    id: 'pension',
    title: '연금',
    desc: '국민연금 10% 시대의 보험료와 기준소득월액, 청년 IRP, 기초연금 개편안을 다룹니다.',
    slugs: [
      '2027-youth-irp-16-5',
      '2027-pension-savings-irp-isa-comparison',
      'national-pension',
      '2027-national-pension-retroactive-payment',
      '2027-july-national-pension-standard-income',
      '2027-april-basic-pension-reform',
    ],
  },
  {
    id: 'welfare',
    title: '복지·지원금',
    desc: '기준 중위소득과 생계급여, 육아휴직급여, 근로장려금, 청년미래적금과 학자금 지원을 모았습니다.',
    slugs: [
      '2027-median-income-livelihood',
      '2027-parental-leave-benefit',
      'work-incentive',
      '2027-youth-future-savings-3rd',
      '2027-national-scholarship-1st',
      '2027-student-loan-first-semester',
    ],
  },
  {
    id: 'housing',
    title: '주택·부동산',
    desc: '종합부동산세와 재산세 일정, 전세대출 보증 제한, 청약통장 전환과 주택연금을 정리했습니다.',
    slugs: [
      '2027-comprehensive-property-tax',
      '2027-july-property-tax',
      '2027-september-property-tax-second-half',
      '2027-jeonse-loan-guarantee-restriction',
      '2027-housing-subscription-conversion',
      '2027-housing-pension-safetrust',
    ],
  },
  {
    id: 'finance',
    title: '금융·저축',
    desc: '생산적금융 ISA, 예금 만기와 배당 일정, 카드포인트 전환과 토큰증권 시행을 다룹니다.',
    slugs: [
      '2027-productive-finance-isa',
      '2027-spring-dividend',
      '2027-february-bok-rate-deposit-maturity',
      '2027-may-card-point-local-voucher',
      '2027-token-securities',
    ],
  },
];

// 2027년 월별 일정. 각 근거 글에서 날짜를 확인한 항목만 넣는다.
export const SCHEDULE_ROWS = [
  {
    when: '1월 15일',
    what: '2026년 귀속 연말정산 간소화 서비스 개통 예정',
    href: '/blog/2027-january-tax-calendar',
    label: '2027년 1월 세금 달력',
  },
  {
    when: '1월 16일~2월 1일',
    what: '자동차세 연납 신청',
    note: '1월에 1년 치를 내면 연세액의 4.58%를 공제받습니다.',
    href: '/blog/2027-car-tax-prepayment',
    label: '2027년 자동차세 연납',
  },
  {
    when: '1월 25일',
    what: '2026년 2기 부가가치세 확정신고',
    href: '/blog/2027-january-vat-final-return',
    label: '2027년 1월 부가가치세 확정신고',
  },
  {
    when: '3월 2일',
    what: '가상자산·이자배당 명세서 제출',
    href: '/blog/2027-march-tax-calendar',
    label: '2027년 3월 세금 달력',
  },
  {
    when: '3월 10일',
    what: '지급명세서·원천세 신고',
    href: '/blog/2027-march-tax-calendar',
    label: '2027년 3월 세금 달력',
  },
  {
    when: '3월 31일',
    what: '법인세 신고',
    note: '환급금 법정 기한은 4월 9일입니다.',
    href: '/blog/2027-march-tax-calendar',
    label: '2027년 3월 세금 달력',
  },
  {
    when: '4월',
    what: '직장가입자 건강보험료 정산',
    note: '2026년 보수총액과 기납부 보험료의 차이를 4월 급여에서 정산합니다.',
    href: '/blog/2027-april-health-insurance-settlement',
    label: '2027년 4월 건강보험료 정산',
  },
  {
    when: '4월 26일',
    what: '1기 부가가치세 예정신고',
    href: '/blog/2027-april-vat-prepayment',
    label: '2027년 4월 부가가치세',
  },
  {
    when: '5월 31일',
    what: '종합소득세 확정신고',
    note: '5월 31일이 월요일이라 순연이 없고, 성실신고는 6월 30일까지입니다.',
    href: '/blog/2027-may-comprehensive-income-tax-prep',
    label: '2027년 5월 종합소득세 준비',
  },
  {
    when: '6월 1일',
    what: '재산세·종합부동산세 과세기준일',
    href: '/blog/2027-comprehensive-property-tax',
    label: '2027년 종합부동산세 총정리',
  },
  {
    when: '7월 1일',
    what: '국민연금 기준소득월액 변경',
    note: '2027년 7월분 상·하한은 고시 전입니다.',
    href: '/blog/2027-july-national-pension-standard-income',
    label: '2027년 7월 국민연금 기준소득월액',
  },
  {
    when: '7월 16일~31일',
    what: '주택 재산세 1기 납부',
    note: '7월 31일이 토요일이라 8월 2일까지 연장됩니다.',
    href: '/blog/2027-july-property-tax',
    label: '2027년 7월 주택 재산세',
  },
  {
    when: '7월 26일',
    what: '1기 부가가치세 확정신고',
    href: '/blog/2027-july-vat-final-return',
    label: '2027년 7월 부가가치세 확정신고',
  },
  {
    when: '8월 31일',
    what: '성실신고 종합소득세 분납, 법인세 중간예납',
    href: '/blog/2027-august-sincerity-installment-corporate-interim',
    label: '2027년 8월 분납과 중간예납',
  },
  {
    when: '9월 16일~30일',
    what: '재산세 후반기 납부',
    note: '주택분 재산세 나머지 1/2과 토지분이 대상입니다.',
    href: '/blog/2027-september-property-tax-second-half',
    label: '2027년 9월 재산세 후반기',
  },
  {
    when: '9월 30일',
    what: '청약통장 전환 기한',
    href: '/blog/2027-housing-subscription-conversion',
    label: '2027년 청약통장 전환',
  },
  {
    when: '10월 25일',
    what: '2기 부가가치세 예정신고',
    href: '/blog/2027-october-vat-preliminary-notice',
    label: '2027년 10월 부가가치세',
  },
  {
    when: '12월 1일~15일',
    what: '종합부동산세 납부',
    note: '분납 신청도 같은 기간에 합니다.',
    href: '/blog/2027-comprehensive-property-tax',
    label: '2027년 종합부동산세 총정리',
  },
  {
    when: '12월 31일',
    what: '연금저축·IRP 납입 마감',
    note: '2027년 귀속 세액공제를 받으려면 이날까지 넣어야 합니다.',
    href: '/blog/2027-november-year-end-tax-isa',
    label: '2027년 11월 연말정산 미리보기',
  },
];

// 2026년 12월 30일 기준으로 표결·공포·고시·발표가 끝나지 않은 항목.
export const PENDING_ITEMS = [
  {
    status: '표결 전',
    title: '기초연금 4월 개편',
    body: '2026년 12월 30일 기준 국회 본회의 표결 전입니다. 월 38만 원은 정부안이고 2027년 예산은 확정됐습니다.',
    sources: [
      { href: '/blog/2027-april-basic-pension-reform', label: '2027년 4월 기초연금 개편' },
      { href: '/blog/basic-pension', label: '2027 기초연금' },
    ],
  },
  {
    status: '발표 전',
    title: '과세표준 구간 인상과 식대 비과세',
    body: '2026년 12월 29일 재정경제부 발표안입니다. 6% 구간 상한 1,400만 원을 1,500만 원으로, 15% 구간 상한 5,000만 원을 5,300만 원으로 올리고 식대 비과세를 월 20만 원에서 25만 원으로 늘리는 내용이며, 국회 통과 전입니다.',
    sources: [
      { href: '/blog/2027-income-tax-bracket-meal-allowance-proposal', label: '과세표준·식대 비과세 발표안' },
    ],
  },
  {
    status: '공포 전',
    title: '지방세특례제한법 개정안',
    body: '2026년 12월 29일 국회 본회의를 통과했고 공포 전입니다. 생애최초 취득세 감면 확대와 전기차 취득세 감면 연장이 담겼고, 전기차 감면 한도는 2027년 90만 원, 2028년과 2029년 각 70만 원입니다.',
    sources: [
      { href: '/blog/2027-october-audit-tax-watchlist', label: '2027년 10월 세법 개정 워치리스트' },
      { href: '/blog/2027-car-tax-prepayment', label: '2027년 자동차세 연납' },
    ],
  },
  {
    status: '표결 전',
    title: '1세대 1주택 재산세 세율 특례 연장',
    body: '지방세법 개정안이 2026년 12월 29일 필리버스터로 표결에 이르지 못해 12월 30일 기준 공포 전입니다. 2027년 7월 재산세에 적용될 세율 특례라 최종 의결과 공포 여부를 확인해야 합니다.',
    sources: [
      { href: '/blog/2027-october-audit-tax-watchlist', label: '2027년 10월 세법 개정 워치리스트' },
      { href: '/blog/2027-july-property-tax', label: '2027년 7월 주택 재산세' },
    ],
  },
  {
    status: '고시 전',
    title: '2027년 7월 국민연금 기준소득월액 상·하한',
    body: '2026년 7월부터 2027년 6월까지는 상한 659만 원, 하한 41만 원이 적용됩니다. 2027년 7월분 상·하한은 2027년 3월 말까지 고시할 예정이고 12월 30일 기준 고시 전입니다.',
    sources: [
      { href: '/blog/2027-july-national-pension-standard-income', label: '2027년 7월 국민연금 기준소득월액' },
    ],
  },
  {
    status: '발표 전',
    title: '생산적금융 ISA 계좌 출시일',
    body: '법 시행일은 2027년 1월 1일로 확정됐지만 계좌 출시일과 세부 시행령은 12월 30일 기준 발표 전입니다. 1월 1일은 법 시행일이지 가입 가능일로 정해진 날이 아닙니다.',
    sources: [
      { href: '/blog/2027-productive-finance-isa', label: '생산적금융 ISA' },
    ],
  },
  {
    status: '확인 전',
    title: '청년 IRP의 청년 범위',
    body: '2027년 납입분부터 소득 요건 없이 15% 세액공제를 적용하지만, 청년에 해당하는 나이와 요건을 정하는 시행령은 12월 30일 기준 확인되지 않았습니다.',
    sources: [
      { href: '/blog/2027-youth-irp-16-5', label: '2027년 청년 IRP 16.5%' },
    ],
  },
];

export const CALCULATORS = [
  {
    href: '/blog/salary-calculator',
    title: '연봉 실수령액 계산기',
    why: '2027년 4대보험료율과 세금을 반영한 월 실수령액을 계산합니다.',
  },
  {
    href: '/blog/2027-four-major-insurance-rates',
    title: '2027년 4대보험료 총정리',
    why: '월급별 국민연금·건강보험·장기요양·고용보험 공제액을 표로 봅니다.',
  },
  {
    href: '/blog/acquisition-tax-calculator',
    title: '취득세 계산기',
    why: '주택 취득세와 생애최초 감면을 함께 계산합니다.',
  },
  {
    href: '/blog/property-tax-calculator',
    title: '재산세 계산기',
    why: '2027년 7월 재산세를 1주택 특례 연장과 종료 가정으로 비교합니다.',
  },
  {
    href: '/blog/car-tax-calculator',
    title: '자동차세 계산기',
    why: '배기량과 차령별 세액, 1월 연납 공제액을 확인합니다.',
  },
  {
    href: '/blog/2027-comprehensive-property-tax',
    title: '종합부동산세 총정리',
    why: '공시가 15억·20억·30억·50억 원의 2026년과 2027년 세액을 비교합니다.',
  },
];

export const FAQ = [
  {
    q: '2027년 1월 1일부터 월급에서 바로 달라지는 것은 무엇인가요?',
    a: '국민연금 보험료율이 9.5%에서 10%로 올라 근로자 부담이 4.75%에서 5.0%가 됩니다. 장기요양보험료는 건강보험료 대비 13.14%에서 13.90%로, 고용보험 실업급여 보험료율은 1.8%에서 2.0%로 오릅니다. 건강보험료율은 7.19%로 동결입니다. 2027년 1월분 급여명세서부터 적용됩니다.',
    sources: [
      { href: '/blog/2027-four-major-insurance-rates', label: '2027년 4대보험료 총정리' },
      { href: '/blog/2027-january-paystub', label: '2027년 1월 월급명세서' },
    ],
  },
  {
    q: '4대보험료는 2026년보다 얼마나 더 내나요?',
    a: '월급 300만 원 가정에서 2026년보다 11,320원 늘어 302,841원이 됩니다. 국민연금과 장기요양보험료 인상이 대부분이고 건강보험료율은 그대로입니다. 내 월급 기준 금액은 연봉 실수령액 계산기에서 확인할 수 있습니다.',
    sources: [
      { href: '/blog/2027-four-major-insurance-rates', label: '2027년 4대보험료 총정리' },
      { href: '/blog/salary-calculator', label: '연봉 실수령액 계산기' },
    ],
  },
  {
    q: '2027년 1~2월 연말정산에도 2027년 변경이 적용되나요?',
    a: '적용되지 않습니다. 2027년 1~2월에 하는 연말정산은 2026년 귀속이라 종전 기준을 씁니다. 월세 세액공제 한도 1,000만 원에서 1,400만 원, 부양가족 소득금액 100만 원에서 300만 원, 청년 IRP 15% 같은 2027년 귀속 변경은 2028년 1~2월 정산부터 적용됩니다.',
    sources: [
      { href: '/blog/2027-year-end-tax-changes', label: '2027년 귀속 연말정산 변경점 3가지' },
      { href: '/blog/2027-december-13th-salary-2028-paystub', label: '2027년 12월 13월의 월급' },
    ],
  },
  {
    q: '기초연금 인상은 언제부터인가요?',
    a: '2027년 4월 개편안은 2026년 12월 30일 기준 국회 본회의 표결 전입니다. 월 38만 원은 정부안이고 2027년 예산은 확정됐습니다. 2027년 1월 기준연금액도 고시 전이라, 개편 내용은 표결과 고시 결과에 따라 달라질 수 있습니다.',
    sources: [
      { href: '/blog/2027-april-basic-pension-reform', label: '2027년 4월 기초연금 개편' },
      { href: '/blog/basic-pension', label: '2027 기초연금' },
    ],
  },
  {
    q: '종합부동산세는 2027년에 바로 바뀌나요?',
    a: '2027년 6월 1일 과세기준일에 성립하는 납세의무부터 적용됩니다. 실거주 1세대 1주택 기본공제가 12억 원에서 14억 원으로 늘고, 공정시장가액비율 하한은 60%에서 70%로 올라갑니다. 2027년에 적용할 공정시장가액비율은 2026년 12월 30일 기준 발표 전입니다. 납부 기간은 12월 1일부터 15일까지입니다.',
    sources: [
      { href: '/blog/2027-comprehensive-property-tax', label: '2027년 종합부동산세 총정리' },
    ],
  },
  {
    q: '생산적금융 ISA는 언제 가입할 수 있나요?',
    a: '생산적금융 ISA는 조세특례제한법(법률 제22152호)으로 2027년 1월 1일 시행됩니다. 이자와 배당을 합쳐 2억 원까지 비과세이고 연간 한도는 2,000만 원이며 계약 기간은 3년 이상입니다. 계좌 출시일과 세부 시행령은 2026년 12월 30일 기준 발표 전이라 1월 1일에 바로 가입할 수 있다는 뜻이 아닙니다.',
    sources: [
      { href: '/blog/2027-productive-finance-isa', label: '생산적금융 ISA' },
    ],
  },
  {
    q: '2027년 최저임금은 얼마인가요?',
    a: '시간급 10,700원입니다. 2026년 10,320원보다 380원(3.7%) 오른 금액이고, 주 40시간 기준 월 209시간을 채우면 월 2,236,300원입니다. 2027년 1월 1일부터 12월 31일까지 적용됩니다.',
    sources: [
      { href: '/blog/2027-minimum-wage', label: '2027년 최저임금' },
    ],
  },
];
