// 시리즈 허브 + 글 하단 자동 내부링크 단일 소스.
// site.js의 각 글에 붙인 series·tags를 읽어 허브 카드와 관련글 3개를 만든다.
import { ALL_POSTS } from './site';

export const TAG_LABELS = {
  tax: '세금',
  salary: '급여',
  'health-insurance': '건강보험',
  pension: '연금',
  welfare: '복지',
  housing: '주택',
  loan: '대출',
  subscription: '청약',
  'property-tax': '재산세',
  'acquisition-tax': '취득세',
  jeonse: '전세',
  insurance: '보험',
  card: '카드',
  bank: '은행',
  deposit: '예금',
  investment: '투자·저축',
  seasonal: '시즌',
  calculator: '계산기',
  business: '사업·부가세',
  electricity: '전기요금',
};

// 글별 기준일(카드·최신순 정렬용). postMeta와 같은 날짜를 사용한다.
export const POST_DATES = {
  'basic-pension': '2026-08-01',
  '2027-april-basic-pension-reform': '2026-12-24',
  'national-pension': '2026-12-30',
  'basic-pension-deduction': '2026-09-02',
  'long-term-care-insurance': '2026-09-02',
  'health-insurance-dependent': '2026-12-30',
  'health-insurance-refund': '2026-12-30',
  '2027-health-insurance-rate': '2026-12-30',
  '2027-january-paystub': '2026-12-30',
  'work-incentive': '2026-12-30',
  'car-tax-calculator': '2026-12-30',
  'unemployment-benefits': '2026-12-30',
  '2027-car-tax-prepayment': '2026-12-30',
  '2027-january-tax-calendar': '2026-12-24',
  '2027-productive-finance-isa': '2026-12-30',
  '2027-youth-future-savings-3rd': '2026-12-30',
  '2026-year-end-tax-refund-timing': '2026-12-30',
  '2027-youth-irp-16-5': '2026-12-30',
  '2027-regional-health-insurance-january': '2026-12-30',
  '2027-may-comprehensive-income-tax-prep': '2026-12-30',
  '2027-march-tax-calendar': '2026-12-30',
  '2027-feb-business-status-report': '2026-12-24',
  '2027-midyear-leaver-year-end-tax': '2026-12-24',
  '2027-severance-irp-transfer': '2026-12-30',
  '2027-april-vat-prepayment': '2026-12-30',
  'salary-calculator': '2026-12-30',
  'severance-pay-calculator': '2026-09-01',
  'interest-calculator': '2026-12-30',
  'dcc-calculator': '2026-12-30',
  'electricity-bill': '2026-12-30',
  'contract-power-calculator': '2026-12-30',
  'ev-charging-calculator': '2026-12-30',
  'year-end-tax': '2026-12-30',
  '2026-year-end-tax-changes': '2026-12-30',
  '2027-minimum-wage': '2026-12-30',
  'credit-card-loss-report-guide': '2026-12-30',
  '2027-lunar-new-year-overseas-payment': '2026-12-24',
  '2027-february-bok-rate-deposit-maturity': '2026-12-30',
  '2027-gen5-health-insurance-conversion': '2026-12-30',
  '2027-april-health-insurance-settlement': '2026-12-24',
  '2027-may-card-point-local-voucher': '2026-12-30',
  '2027-spring-dividend': '2026-12-29',
  '2027-employment-insurance-80man': '2026-12-30',
  '2027-wage-separate-payment': '2026-12-30',
  '2027-health-outpatient-300': '2026-12-30',
  '2027-january-changes': '2026-12-30',
  '2027-medical-expense-credit': '2026-12-30',
  '2027-monthly-rent-tax-credit': '2026-12-30',
  '2027-retirement-income-tax': '2026-12-30',
  '2027-early-deferred-national-pension': '2026-12-30',
  '2027-health-insurance-dependent': '2026-12-30',
  '2027-year-end-tax-personal-deduction': '2026-12-30',
  '2027-freelancer-3-3-withholding': '2026-12-30',
  '2027-dental-implant-denture-coverage': '2026-12-30',
  '2027-child-benefit-first-1000man': '2026-12-30',
  '2027-seollal-local-subsidy': '2026-12-30',
  '2027-national-health-screening': '2026-12-31',
  '2027-fuel-tax-cut-end': '2026-12-31',
  '2027-national-employment-support': '2026-12-31',
  '2027-january-gas-heating-bill': '2026-12-31',
  '2027-benefit-auto-payment': '2026-12-31',
  '2027-ev-subsidy-tax': '2026-12-31',
  '2027-unemployment-vs-national-employment': '2026-12-31',
  '2027-median-income-livelihood': '2026-12-30',
  '2027-registration-license-tax': '2026-12-30',
  '2027-student-loan-first-semester': '2026-12-30',
  '2027-seollal-holiday-pay': '2026-12-30',
  '2027-march1-holiday-pay': '2026-12-30',
  '2027-seollal-bank-atm': '2026-12-30',
  '2027-national-scholarship-1st': '2026-12-30',
  '2027-token-securities': '2026-12-30',
  '2027-simplified-payment-statement': '2026-12-30',
  '2027-data-portability-right': '2026-12-30',
  'military-savings-credit-score-boost-2027': '2026-12-30',
  '2027-income-tax-bracket-meal-allowance-proposal': '2026-12-30',
  '2027-pension-savings-irp-isa-comparison': '2026-12-30',
  '2027-gift-tax-exemption-limit': '2026-12-30',
  '2027-inheritance-tax-deduction': '2026-12-30',
  '2027-parental-leave-benefit': '2026-12-30',
  'credit-card-income-deduction': '2026-12-30',
  '2027-national-pension-retroactive-payment': '2026-12-30',
  '2027-four-major-insurance-rates': '2026-12-30',
  '2027-comprehensive-property-tax': '2026-12-30',
  'acquisition-tax-calculator': '2026-08-15',
  'property-tax-calculator': '2026-08-20',
  'loan-calculator': '2026-12-30',
  '2027-jeonse-loan-guarantee-restriction': '2026-12-30',
  '2027-housing-pension-safetrust': '2026-12-30',
  '2027-housing-subscription-conversion': '2026-12-30',
  '2027-july-property-tax': '2026-12-24',
  '2027-july-vat-final-return': '2026-12-30',
  '2027-june-fomc-exchange-rate': '2026-12-24',
  '2027-july-national-pension-standard-income': '2026-12-30',
  '2027-august-sincerity-installment-corporate-interim': '2026-12-30',
  '2027-september-property-tax-second-half': '2026-12-24',
  '2027-october-vat-preliminary-notice': '2026-12-30',
  '2027-january-vat-final-return': '2026-12-30',
  '2027-october-audit-tax-watchlist': '2026-12-24',
  '2027-november-year-end-tax-isa': '2026-12-24',
  '2027-december-13th-salary-2028-paystub': '2026-12-30',
  '2027-year-end-tax-changes': '2026-12-30',
  '2027-year-end-tax-simplified-service': '2026-12-30',
  '2028-february-tax-calendar': '2026-12-30',
  '2028-january-tax-calendar': '2026-12-30',
  '2028-february-finance-calendar': '2026-12-30',
};

export const SERIES = {
  '2027-money-guide': {
    id: '2027-money-guide',
    href: '/series/2027-money-guide',
    badge: '2027 머니 가이드',
    title: '2027년 돈 관리 가이드',
    subtitle: '세금·급여·건강보험·연금을 달력 순서로 정리했습니다.',
    heroBig: '2027년 돈 관리,<br /><em>한 곳에서</em>',
    heroSub: '세금·급여·건강보험·연금을 달력 순서로 연결했습니다.',
    description:
      '2027년 1월 연말정산·자동차세 연납부터 4월 건강보험 정산, 5월 종합소득세·카드포인트 전환까지. 세금·급여·건강보험·연금·생활금융 글을 한 곳에서 확인하세요.',
    updated: '2026-12-30',
    highlights: [
      { date: '2027년 1월 1일', label: '2027년 1월부터 달라지는 것 한눈에', href: '/blog/2027-january-changes' },
      { date: '1월 15일', label: '연말정산 간소화 개통 예정', href: '/blog/2027-january-tax-calendar' },
      { date: '1월 16일~2월 1일', label: '자동차세 연납 신청', href: '/blog/2027-car-tax-prepayment' },
      { date: '11월 24일~1월 7일', label: '2027년 1학기 국가장학금 1차 신청', href: '/blog/2027-national-scholarship-1st' },
      { date: '1월 5일~5월 19일', label: '2027년 1학기 학자금대출 신청', href: '/blog/2027-student-loan-first-semester' },
      { date: '2월 6~9일', label: '2027년 설 연휴 알바 공휴일 수당', href: '/blog/2027-seollal-holiday-pay' },
      { date: '2월 27일~3월 1일', label: '2027년 3·1절 연휴 알바 수당', href: '/blog/2027-march1-holiday-pay' },
      { date: '1월 16일~2월 1일', label: '등록면허세 면허분 정기분', href: '/blog/2027-registration-license-tax' },
      { date: '2월 4일', label: '토큰증권 제도 법 시행, 1단계 범위', href: '/blog/2027-token-securities' },
      { date: '1월 20일', label: '생계급여 2027년 기준 적용·지급일', href: '/blog/2027-median-income-livelihood' },
      { date: '2027년 1월', label: '장병내일준비적금 신용가점 실무협의체 구성 예정', href: '/blog/military-savings-credit-score-boost-2027' },
      { date: '2027년', label: '소득세 과세표준·식대 비과세 개정안 국회 심의(12월 29일 발표)', href: '/blog/2027-income-tax-bracket-meal-allowance-proposal' },
      { date: '2027년 1월 1일', label: '생산적금융 ISA 시행·청년 IRP 15%, 절세 계좌 비교', href: '/blog/2027-pension-savings-irp-isa-comparison' },
      { date: '2027년 1월 1일', label: '2027년 증여세 면제 한도, 성인 5,000만 원·미성년 2,000만 원', href: '/blog/2027-gift-tax-exemption-limit' },
      { date: '2027년 1월 1일', label: '2027년 상속세 공제 한도, 일괄공제 5억·배우자 5억~30억', href: '/blog/2027-inheritance-tax-deduction' },
      { date: '2027년 6월 1일', label: '종합부동산세 과세기준일, 실거주 1주택 14억 공제·거주기간 공제', href: '/blog/2027-comprehensive-property-tax' },
      { date: '2027년 1월 1일', label: '2027년 육아휴직급여, 첫 3개월 250만·부모함께 450만', href: '/blog/2027-parental-leave-benefit' },
      { date: '1월 25일', label: '2기 부가가치세 확정신고', href: '/blog/2027-january-vat-final-return' },
      { date: '3월 2일', label: '1월 지급분 상용근로 간이지급명세서', href: '/blog/2027-simplified-payment-statement' },
      { date: '2월 6~9일', label: '설 연휴 은행·ATM 휴무와 이체 한도', href: '/blog/2027-seollal-bank-atm' },
      { date: '2월 20일', label: '본인전송요구권 민간 전 분야 시행', href: '/blog/2027-data-portability-right' },
      { date: '4월 26일', label: '1기 부가가치세 예정신고', href: '/blog/2027-april-vat-prepayment' },
      { date: '5월 22일', label: '5세대 실손보험 전환 마감', href: '/blog/2027-gen5-health-insurance-conversion' },
      { date: '5월 31일', label: '종합소득세 확정신고', href: '/blog/2027-may-comprehensive-income-tax-prep' },
      { date: '2027년 5월', label: '카드포인트 → 지역사랑상품권 개통 목표', href: '/blog/2027-may-card-point-local-voucher' },
      { date: '6월 8~9일', label: 'FOMC·한은 5월 27일', href: '/blog/2027-june-fomc-exchange-rate' },
      { date: '7월 1일', label: '국민연금 기준소득월액 변경', href: '/blog/2027-july-national-pension-standard-income' },
      { date: '7월 26일', label: '1기 부가가치세 확정신고', href: '/blog/2027-july-vat-final-return' },
      { date: '8월 2일·31일', label: '성실신고 분납·법인세 중간예납', href: '/blog/2027-august-sincerity-installment-corporate-interim' },
      { date: '10월 25일', label: '2기 부가가치세 예정신고', href: '/blog/2027-october-vat-preliminary-notice' },
      { date: '2027년 10월', label: '국정감사 세법 개정 워치리스트', href: '/blog/2027-october-audit-tax-watchlist' },
      { date: '12월 31일', label: '연금저축·IRP 납입 마감', href: '/blog/2027-november-year-end-tax-isa' },
      { date: '2028년 1월', label: '국민연금 10.5%·최저임금·건보료율 확인', href: '/blog/2027-december-13th-salary-2028-paystub' },
    ],
    groups: [
      {
        id: 'tax',
        title: '세금·신고',
        description: '연말정산, 부가세, 종합소득세, 자동차세 일정을 날짜순으로 확인합니다.',
        slugs: [
          '2027-medical-expense-credit',
          '2027-monthly-rent-tax-credit',
          '2027-january-changes',
          '2027-january-tax-calendar',
          '2027-registration-license-tax',
          '2027-simplified-payment-statement',
          '2026-year-end-tax-changes',
          'year-end-tax',
          '2026-year-end-tax-refund-timing',
          '2027-midyear-leaver-year-end-tax',
          '2027-march-tax-calendar',
          '2027-may-comprehensive-income-tax-prep',
          '2027-feb-business-status-report',
          '2027-april-vat-prepayment',
          '2027-car-tax-prepayment',
          'car-tax-calculator',
          'work-incentive',
          '2027-minimum-wage',
          '2027-july-vat-final-return',
          '2027-august-sincerity-installment-corporate-interim',
          '2027-october-vat-preliminary-notice',
          '2027-january-vat-final-return',
          '2027-october-audit-tax-watchlist',
          '2027-november-year-end-tax-isa',
          '2027-december-13th-salary-2028-paystub',
          '2027-year-end-tax-changes',
          '2027-year-end-tax-personal-deduction',
          '2027-freelancer-3-3-withholding',
          '2027-income-tax-bracket-meal-allowance-proposal',
          '2027-gift-tax-exemption-limit',
          '2027-inheritance-tax-deduction',
          'credit-card-income-deduction',
          '2027-year-end-tax-simplified-service',
          '2028-february-tax-calendar',
          '2028-january-tax-calendar',
          '2028-february-finance-calendar',
          '2027-comprehensive-property-tax',
        ],
      },
      {
        id: 'salary',
        title: '급여·퇴직',
        description: '월급명세서, 연봉 실수령액, 퇴직금과 실업급여를 정리했습니다.',
        slugs: [
          '2027-january-paystub',
          'salary-calculator',
          'severance-pay-calculator',
          '2027-severance-irp-transfer',
          '2027-retirement-income-tax',
          'unemployment-benefits',
          '2027-employment-insurance-80man',
          '2027-national-employment-support',
          '2027-parental-leave-benefit',
          '2027-wage-separate-payment',
          '2027-seollal-holiday-pay',
          '2027-march1-holiday-pay',
        ],
      },
      {
        id: 'health',
        title: '건강보험',
        description: '2027년 요율, 4월 정산, 지역가입자·피부양자와 실손보험 전환입니다.',
        slugs: [
          '2027-health-insurance-rate',
          '2027-four-major-insurance-rates',
          '2027-health-outpatient-300',
          '2027-dental-implant-denture-coverage',
          '2027-child-benefit-first-1000man',
          '2027-seollal-local-subsidy',
          '2027-national-health-screening',
          '2027-fuel-tax-cut-end',
          '2027-january-gas-heating-bill',
          '2027-benefit-auto-payment',
          '2027-ev-subsidy-tax',
          '2027-unemployment-vs-national-employment',
          '2027-regional-health-insurance-january',
          '2027-health-insurance-dependent',
          '2027-april-health-insurance-settlement',
          'health-insurance-dependent',
          'health-insurance-refund',
          'long-term-care-insurance',
          '2027-gen5-health-insurance-conversion',
        ],
      },
      {
        id: 'pension',
        title: '연금·자산',
        description: '기초연금·국민연금·IRP·청년 자산형성 상품을 모았습니다.',
        slugs: [
          'basic-pension',
          '2027-april-basic-pension-reform',
          'national-pension',
          '2027-national-pension-retroactive-payment',
          '2027-early-deferred-national-pension',
          'basic-pension-deduction',
          '2027-youth-irp-16-5',
          '2027-youth-future-savings-3rd',
          '2027-productive-finance-isa',
          '2027-pension-savings-irp-isa-comparison',
          '2027-spring-dividend',
          '2027-token-securities',
          '2027-july-national-pension-standard-income',
          '2027-median-income-livelihood',
          'military-savings-credit-score-boost-2027',
        ],
      },
      {
        id: 'living',
        title: '생활금융·계산기',
        description: '예금·카드·전기요금처럼 매달 확인하는 생활 금융입니다.',
        slugs: [
          '2027-national-scholarship-1st',
          '2027-data-portability-right',
          '2027-student-loan-first-semester',
          'interest-calculator',
          '2027-february-bok-rate-deposit-maturity',
          'credit-card-loss-report-guide',
          '2027-may-card-point-local-voucher',
          '2027-lunar-new-year-overseas-payment',
          '2027-seollal-bank-atm',
          'dcc-calculator',
          'electricity-bill',
          'contract-power-calculator',
          'ev-charging-calculator',
          '2027-june-fomc-exchange-rate',
        ],
      },
    ],
    cards: {
      'basic-pension': { labels: ['만 65세 이상', '소득 하위 70%'], check: ['월 최대 34만 9,700원', '소득인정액 기준', '신청 방법'] },
      '2027-april-basic-pension-reform': { labels: ['2027.4 개편', '기초연금'], check: ['38만 원 확정 여부', '2027년 4월 시행 시점', '부부 감액'] },
      'national-pension': { labels: ['국민연금', '2027년 보험료'], check: ['월급별 보험료 표', '예상수령액 계산 구조', '감액·증액표와 신청 절차'] },
      'basic-pension-deduction': { labels: ['기초연금', '소득인정액'], check: ['기본재산공제', '금융재산 공제', '국민연금 연계감액'] },
      'long-term-care-insurance': { labels: ['2027년 한도액', '장기요양보험'], check: ['1등급 2,891,400원~700,200원', '재가급여 15% 본인부담', '1~5등급 판정'] },
      'health-insurance-dependent': { labels: ['피부양자'], check: ['소득 항목별 합산 사례', '공시가격별 재산 과표', '90일 신고와 임의계속가입'] },
      'health-insurance-refund': { labels: ['본인부담상한제'], check: ['상한액 기준', '환급금 조회', '신청 방법'] },
      '2027-health-insurance-rate': { labels: ['2027년 요율', '직장·지역'], check: ['건강보험료율 7.19%', '장기요양 0.9994%', '월급 구간별 공제표'] },
      '2027-january-paystub': { labels: ['2027년 1월', '급여명세서'], check: ['국민연금 10%와 고용보험 1.0%', '최저임금 월 2,236,300원', '두루누리 60%와 2월 10일 납부'] },
      'work-incentive': { labels: ['근로장려금'], check: ['2027년 9월 신청분', '180/310/360만 원', '소득 구간별 계산 사례와 재산 요건'] },
      'unemployment-benefits': { labels: ['실업급여'], check: ['2027년 하한 68,480원', '상한 하한의 103% 연동', '소정급여일수'] },
      '2027-employment-insurance-80man': { labels: ['2027 고용보험 가입기준', '월 60시간에서 80만 원으로'], check: ['한 사업장 80만 원 이상 가입', '여러 곳 합산 본인 신청', '실업급여 보험료율 2.0%'] },
      '2027-national-employment-support': { labels: ['2027년 국민취업지원제도', '구직촉진수당 월 65만 원'], check: ['2027년 1월부터 월 65만 원, 최대 6개월 390만 원', 'Ⅰ유형 중위소득 60%, 재산 4억 원, 청년 5억 원', '청년첫취업지원제도 2027년 신설, 취업경험 없는 청년까지'] },
      '2027-wage-separate-payment': { labels: ['2027 임금구분지급제', '민간 건설·조선업 확대'], check: ['도급인 임금비용 구분 매월 지급', '수급인 임금 외 용도 사용 금지', '민간 50억 원·조선 500억 원 기준'] },
      '2027-health-outpatient-300': { labels: ['2027 외래진료 300회', '본인부담 90%'], check: ['301회째부터 요양급여비용 90%', '예외 대상 연도 말까지', '지역 가산분 본인부담 면제'] },
      '2027-dental-implant-denture-coverage': { labels: ['2027 치과 건강보험', '임플란트·틀니·스케일링'], check: ['치아 없는 65세도 임플란트 평생 2개', '1인당 약 230만 원, 레진 13세까지', '본인부담 30%, 스케일링 연 1회'] },
      '2027-child-benefit-first-1000man': { labels: ['2027년 1월 출생아부터', '아이맞이지원금·아동기본수당'], check: ['첫째 1,000만 원, 둘째 1,200만 원, 셋째 이상 1,500만 원', '아동기본수당 월 20만 원, 우대지역 월 30만 원', '7월 시행, 1~6월생 차액 정산, 1월 21일 신청 폐지'] },
      '2027-seollal-local-subsidy': { labels: ['2027년 설 지자체 민생지원금', '정읍 30만 원 등 6개 지역'], check: ['정읍 30만 원, 1월 11일~2월 5일 신청, 첫 주 끝자리 5부제', '기장 30만 원, 성주, 장성, 횡성 20만 원, 무안 10만 원', '전국민 지급 아님, 1월 1~10일 추가 공고 가능'] },
      '2027-national-health-screening': { labels: ['2027년 국가건강검진 대상', '흉부 X선 50세, 의료급여 12개 항목'], check: ['홀수년도 출생자 2년 주기, 비사무직은 매년', '흉부 X선 50세 이상, 20~49세 고위험 70개 직종', '66세 이상 의료급여 7개에서 12개 항목'] },
      '2027-fuel-tax-cut-end': { labels: ['유류세 인하 1월 31일 종료', '휘발유 122원, 경유 145원'], check: ['휘발유 15%(122원), 경유와 부탄 25%(145원, 51원)', '2027년 1월 31일까지 적용, 2월 이후 세율은 발표 전', '40ℓ 휘발유 4,880원, 월 200ℓ 24,400원 증가'] },
      '2027-january-gas-heating-bill': { labels: ['서울 주택용 도시가스 22.5268원', '경감 월 14만 8천 원·캐시백'], check: ['서울 주택용 MJ당 22.5268원, 기본요금 1,250원', '주택용 도매 20.8495원 동결, 1월 소매표 확인 필요', '경감 2027년 11월 30일까지, 캐시백 3월 31일까지'] },
      '2027-benefit-auto-payment': { labels: ['2027년 1월 21일 복지급여', '신청 절차 폐지·신청 간주'], check: ['아동수당, 부모급여, 첫만남이용권 신청 없이 출생한 달부터 지급', '1월 1~20일 출생아는 60일 안에 직접 신청', '기초연금과 장애인연금은 신청 간주, 생계급여는 직권신청'] },
      '2027-ev-subsidy-tax': { labels: ['2027년 전기차 보조금 43만 대', '개소세 200만 원, 취득세 90만 원'], check: ['예산 2조 1,403억 원, 물량 30만 대에서 43만 대', '세제 혜택 6,000만 원 차 569만 원에서 376만 원', '취득세 감면 공포 여부 12월 31일 확인 필요'] },
      '2027-unemployment-vs-national-employment': { labels: ['실업급여와 국민취업지원제도 비교', '하한 68,480원·월 65만 원'], check: ['구직급여 120일 8,217,600원, Ⅰ유형 6개월 390만 원', '수급 중 참여 불가, 뒤 Ⅱ유형 바로·Ⅰ유형 6개월', '2027년 상한 계산값 70,534원, 청년첫취업 발표 전'] },
      '2027-january-changes': { labels: ['2027년 1월 1일', '달라지는 것 한눈에'], check: ['국민연금 10%·고용보험 2.0%·최저임금 10,700원', '외래진료 300회 본인부담 90%', '1~2월 세금·신고 일정'] },
      '2027-medical-expense-credit': { labels: ['2027 연말정산 의료비', '3% 초과분 15%'], check: ['일반 부양가족 연 700만 원 한도', '본인·6세 이하·65세 이상·장애인 한도 없음', '2027년 1월 15일 간소화 개통 예정'] },
      '2027-monthly-rent-tax-credit': { labels: ['2027 월세 세액공제', '한도 1,400만 원'], check: ['2026년 귀속 1,000만 원, 2027년 1월 1일 지급분부터 1,400만 원', '공제율 15%, 5,500만 원 이하·청년 17%', '제외되는 월세와 신청 서류 3종'] },
      'car-tax-calculator': { labels: ['자동차세 계산'], check: ['배기량', '차령 경감', '연납 할인'] },
      '2027-car-tax-prepayment': { labels: ['2027.1~2', '자동차세 연납'], check: ['1월 16일~2월 1일', '실효 4.58%', '차령별 절감액·환급'] },
      '2027-january-tax-calendar': { labels: ['2027년 1월', '세금 달력'], check: ['1월 15일 연말정산', '1월 25일 부가세', '2월 1일 간이지급명세서'] },
      '2027-simplified-payment-statement': { labels: ['2027년 월별 제출', '상용근로소득'], check: ['1월 지급분 3월 2일 마감', '가산세 한시 특례', '세액공제 대상 구분'] },
      '2027-registration-license-tax': { labels: ['2027년 1월', '등록면허세 면허분'], check: ['1월 16일~2월 1일', '1종 67,500원~5종 18,000원', '기한 후 3% 가산세'] },
      '2027-median-income-livelihood': { labels: ['2027년 1월 적용', '생계급여'], check: ['1인 875,533원·4인 2,217,563원', '중위소득 6.70% 인상', '지급일 매월 20일'] },
      '2027-national-scholarship-1st': { labels: ['2027년 1학기', '국가장학금'], check: ['1차 신청 1월 7일 18시', '학자금 지원구간 가~마 5구간', 'Ⅰ유형 가 구간 600만 원'] },
      '2027-token-securities': { labels: ['2027년 2월 4일', '토큰증권 제도'], check: ['전자증권법·자본시장법 시행', '1단계 기관·사모와 공모 조각투자', '개인 상품 일정 미확인'] },
      '2027-data-portability-right': { labels: ['2027년 2월 20일', '개인정보 전송요구권'], check: ['평균매출액 1,800억 원 초과와 100만 명 이상', '본인전송 먼저, 제3자전송은 3개 분야', '지체 없이 전송, 118 신고'] },
      'military-savings-credit-score-boost-2027': { labels: ['장병내일준비적금', '신용가점 추진'], check: ['마이데이터 신용점수 올리기로 지금 신청', '2027년 1월 실무협의체 구성 예정', '가점 점수·시행일은 발표 전'] },
      '2027-income-tax-bracket-meal-allowance-proposal': { labels: ['12월 29일 발표안', '과세표준·식대 비과세'], check: ['6% 구간 1,500만 원·15% 구간 5,300만 원', '식대 비과세 월 25만 원(연 60만 원)', '국회 통과 전, 2027년 소득분 적용 계획'] },
      '2027-student-loan-first-semester': { labels: ['2027년 1학기', '학자금대출'], check: ['1월 5일~5월 19일', '금리 1.7% 동결', '상환기준소득 3,240만 원'] },
      '2027-seollal-holiday-pay': { labels: ['2027 설 연휴', '알바 공휴일 수당'], check: ['2월 6~9일 4일 모두 공휴일', '5인 이상·주 15시간 이상', '쉬면 85,600원·일하면 214,000원'] },
      '2027-march1-holiday-pay': { labels: ['2027년 3·1절', '알바 공휴일 수당'], check: ['3월 1일(월) 하루만 유급휴일', '월요일이라 대체공휴일 없음', '쉬면 85,600원·일하면 214,000원'] },
      '2027-productive-finance-isa': { labels: ['2027.1.1 시행', 'ISA'], check: ['총 2억 원·이자·배당 비과세', '일반 ISA·연금저축 비교', '계좌 출시일 발표 전'] },
      '2027-pension-savings-irp-isa-comparison': { labels: ['연금저축·IRP·ISA 비교', '2027년 절세 계좌'], check: ['세액공제 900만 원, 12~15%', 'ISA 비과세 200만·400만 원', '생산적금융 ISA 총 2억 원 비과세'] },
      '2027-gift-tax-exemption-limit': { labels: ['2027 증여세 면제 한도', '성인 5,000만·미성년 2,000만'], check: ['배우자 6억 원·10년 합산', '혼인·출산 공제 합쳐 1억 원', '신고세액공제 3%·신고기한 3개월'] },
      '2027-inheritance-tax-deduction': { labels: ['2027 상속세 공제 한도', '일괄 5억·배우자 5억~30억'], check: ['기초 2억·자녀 5,000만·연로자 5,000만', '배우자 공제 실제 상속액·법정지분 한도', '신고기한 6개월·신고세액공제 3%'] },
      '2027-parental-leave-benefit': { labels: ['2027 육아휴직급여', '첫 3개월 250만·부모함께 450만'], check: ['1~3개월 250만·4~6개월 200만·7개월~ 160만', '부모함께육아휴직제 450만·한부모 300만', '사후지급금 폐지·육아기 단축 250만'] },
      'credit-card-income-deduction': { labels: ['신용카드 소득공제', '총급여 25%·한도 300만'], check: ['신용 15%·체크 30%·전통시장·대중교통 40%', '기본한도 300만·250만, 추가한도 300만·200만', '2027년 귀속 추가한도 200만·100만'] },
      '2027-national-pension-retroactive-payment': { labels: ['국민연금 추납·반납·임의가입', '12월 9.5%·2027년 10%'], check: ['추납 대상 6가지와 119개월 한도', '산정식·분할 60회·12월 특례', '임의가입·임의계속·반납금·A값 3,193,511원'] },
      '2027-four-major-insurance-rates': { labels: ['2027년 4대보험료', '국민연금 10%·건강보험 7.19%'], check: ['장기요양 0.9994%·실업급여 2.0%', '월급 300만 원 302,841원', '2026년 대비 11,320원'] },
      '2027-comprehensive-property-tax': { labels: ['2027년 종합부동산세', '실거주 14억·비율 70%'], check: ['과표 14억·12억, 거주 5~15년 20~50%', '2주택 이하 0.5~3.5%·3주택 0.5~5.0%', '공시 20억 46.4만·50억 1,662.0만'] },
      '2027-youth-future-savings-3rd': { labels: ['청년미래적금 3차', '2027년 1분기 계획'], check: ['3차 신규모집 정확한 날짜 미공고', '기존 비수도권 중소기업 우대형 소급 신청: 1월 8일 18시 마감', '기존 참여자 소급신청과 3차 모집은 별도'] },
      '2026-year-end-tax-refund-timing': { labels: ['2026년 귀속', '연말정산'], check: ['일괄제공 동의 1월 19일', '회사 제출 3월 10일', '법정 지급기한 4월 9일'] },
      '2027-youth-irp-16-5': { labels: ['청년 IRP', '2027년 납입분'], check: ['15%(지방세 포함 16.5%)', '청년 범위 발표 전', 'IRP 수수료 0.09%'] },
      '2027-regional-health-insurance-january': { labels: ['지역가입자', '1월 고지서'], check: ['건강보험료율 7.19%', '상한 4,715,790원', '납부기한 2월 10일'] },
      '2027-may-comprehensive-income-tax-prep': { labels: ['2027년 5월', '종합소득세'], check: ['5월 31일 월요일 신고', '12월 29일 발표안은 발표 전', '11월 30일 중간예납 고지'] },
      '2027-march-tax-calendar': { labels: ['2027년 3월', '사장님 세금'], check: ['3월 세무일정 33건', '3월 10일 지급명세서와 환급신청', '4월 9일 환급 법정기한'] },
      '2027-feb-business-status-report': { labels: ['2027년 2월', '면세사업자'], check: ['2월 10일 신고', '2026귀속 간주임대료', '무실적 신고'] },
      '2027-midyear-leaver-year-end-tax': { labels: ['중도퇴사·이직'], check: ['퇴직 당월 정산', '전 직장 합산', '5월 31일 확정신고'] },
      '2027-severance-irp-transfer': { labels: ['퇴직금', 'IRP'], check: ['60일 내 IRP 이전', 'IRP 중도인출 7가지', '연금수령한도와 16.5%'] },
      '2027-retirement-income-tax': { labels: ['2027 퇴직소득세', '근속연수별 계산'], check: ['근속연수 공제와 환산급여 공제 5구간', '3년 3,000만 원부터 25년 3억 원까지 계산 예시', 'IRP 이연과 연금 수령 70%·60%·50%'] },
      '2027-early-deferred-national-pension': { labels: ['조기·연기 수령', '손익분기 계산'], check: ['조기 1년 6% 감액, 최대 70%', '연기 1년 7.2% 증액, 최대 136%', '손익분기 76.7세와 83.9세'] },
      '2027-health-insurance-dependent': { labels: ['피부양자 자격', '지역 전환 계산'], check: ['소득 2,000만 원, 재산 과표 5억 4,000만 원', '2026년 9월분부터 전환자 경감 종료', '지역 전환 시 월 187,878원(가정)'] },
      '2027-year-end-tax-personal-deduction': { labels: ['부양가족 인적공제', '2027년 귀속'], check: ['소득금액 300만 원, 총급여 750만 원', '기본공제 150만 원과 추가공제 네 가지', '맞벌이와 형제 배분 절감 차이'] },
      '2027-freelancer-3-3-withholding': { labels: ['프리랜서 원천징수', '5월 신고'], check: ['2027년 지급분 2.2%', '단순경비율과 3,600만 원', '3,000만 원 환급 271,260원'] },
      '2027-april-vat-prepayment': { labels: ['2027년 4월', '부가세'], check: ['4월 26일 기한', '카드매출 1.3% 연장', '7월 26일 신고'] },
      'salary-calculator': { labels: ['연봉', '실수령액'], check: ['4대보험료', '소득세', '월 실수령액'] },
      'severance-pay-calculator': { labels: ['퇴직금 계산'], check: ['3개월 평균임금', '근속연수', 'IRP 이전'] },
      'interest-calculator': { labels: ['예금 이자'], check: ['단리·복리', '세후 수령액', '과세 조건'] },
      'dcc-calculator': { labels: ['해외결제', 'DCC 계산기'], check: ['원화 결제 3~8%', '현지통화 결제 비교', '카드사별 수수료 확인'] },
      'electricity-bill': { labels: ['전기요금'], check: ['여름·겨울 누진제', '2027년 1분기 연료비조정단가', '에너지바우처·복지할인'] },
      'contract-power-calculator': { labels: ['상가 전기'], check: ['계약전력', '초과사용 요금', '월 전기요금'] },
      'ev-charging-calculator': { labels: ['전기차 충전'], check: ['완속·급속·구독', '주행거리·전비', '월 충전비'] },
      'year-end-tax': { labels: ['연말정산'], check: ['카드 공제', '연금저축·IRP', '13월의 월급'] },
      '2026-year-end-tax-changes': { labels: ['2026년 귀속', '7가지 변경'], check: ['월세·보육수당', '카드·국민성장펀드', '2027년 일정'] },
      '2027-minimum-wage': { labels: ['2027년', '최저임금'], check: ['시간급 10,700원', '월 2,236,300원', '주휴수당'] },
      'credit-card-loss-report-guide': { labels: ['카드 분실', '60일'], check: ['즉시 신고', '60일 보상 검토 기간', '이의제기·분쟁조정'] },
      '2027-lunar-new-year-overseas-payment': { labels: ['2027 설 연휴', '해외결제'], check: ['2월 6~9일 연휴', '원화 결제 DCC 3~8%', '현지통화 결제'] },
      '2027-seollal-bank-atm': { labels: ['2027 설 연휴', '은행·ATM'], check: ['2월 6~9일 영업점 휴무', '공휴일 ATM 수수료', '2월 10일 자동이체'] },
      '2027-february-bok-rate-deposit-maturity': { labels: ['2027.2.25', '금통위·예금'], check: ['결정회의 8회 일정', '갈아타기 세후 차이', '예금자보호 1억 원 분산'] },
      '2027-gen5-health-insurance-conversion': { labels: ['1·2세대 실손', '2027.5.22 마감'], check: ['5세대 전환 기간', '3년 50% 할인', '3년 후 100% 부담'] },
      '2027-april-health-insurance-settlement': { labels: ['직장가입자', '4월 정산'], check: ['4월 급여명세서', '2026년 보수총액 정산', '분할납부 신청 기한'] },
      '2027-spring-dividend': { labels: ['2027년 봄 배당금', '기준일·배당락일·지급일'], check: ['12월 28일 매수 마감·29일 배당락', '결산배당 4월 지급 예상·미공고', '15.4% 원천징수·고배당 분리과세'] },
      '2027-may-card-point-local-voucher': { labels: ['2027년 5월 목표', '카드포인트'], check: ['현금 아닌 지역사랑상품권', '1만~50만 포인트 계산 사례', '상품권 5년·환불 60% 기준'] },
      '2027-july-vat-final-return': { labels: ['2027년 7월', '부가세 확정신고'], check: ['7월 26일 월요일', '세액공제 1.3%·의제매입 9/109', '기한 후 신고 75% 감면'] },
      '2027-june-fomc-exchange-rate': { labels: ['2027년 6월', 'FOMC·환율'], check: ['6월 8~9일 FOMC', '한은 5월 27일·7월 15일', '기준금리 3.25%·환전 비용'] },
      '2027-july-national-pension-standard-income': { labels: ['2027년 7월', '국민연금 기준'], check: ['요율 10%는 1월부터', '두루누리 60%·청년 41,000원', '2027년 7월 상·하한 고시 전'] },
      '2027-august-sincerity-installment-corporate-interim': { labels: ['2027년 8월', '성실신고·법인세'], check: ['8월 16일 대체공휴일·8월 31일 기한 유지', '성실신고 기준 15억·7억 5천만·5억 원', '확인비용 60% 공제·가결산 계산'] },
      '2027-october-vat-preliminary-notice': { labels: ['2027년 10월', '2기 부가세 예정고지'], check: ['10월 25일 예정신고', '예정고지 50%와 납부 방법', '세금계산서와 간이과세, 2028년 1월 25일'] },
      '2027-january-vat-final-return': { labels: ['2027년 1월', '2기 부가세 확정신고'], check: ['1월 25일 월요일', '개인 7~12월·법인 예정신고 10~12월', '10월 예정고지 기납부세액 차감'] },
      '2027-october-audit-tax-watchlist': { labels: ['2027년 10월', '국감 세법 워치리스트'], check: ['국감은 논의·확정은 본회의', '2026년 사례와 2027년 미공고', '2028년 세법 미확정'] },
      '2027-november-year-end-tax-isa': { labels: ['2027년 11월', '연말정산·ISA'], check: ['미리보기 일정 미공지', '2026년 기준 900만 원', 'ISA는 계좌별 만기'] },
      '2027-december-13th-salary-2028-paystub': { labels: ['2027년 12월', '13월의 월급·2028년 1월'], check: ['13월의 월급은 환급 또는 추가 납부', '2028년 최저임금·건보료율 미정', '2027년 귀속 변경·간소화 발표 전'] },
      '2027-year-end-tax-changes': { labels: ['2027년 귀속', '연말정산 변경 3가지'], check: ['월세 1,400만 원·청년 17%', '신용카드 추가한도 200만 원·100만 원', '청년 IRP 15%·2027년 1월 일정'] },
      '2027-year-end-tax-simplified-service': { labels: ['2027년 귀속', '간소화 서비스'], check: ['2028년 1월 15일은 토요일', '청년 월세 17%, 한도 1,400만 원', '12월 29일 식대 25만 원 발표 전'] },
      '2028-february-tax-calendar': { labels: ['2028년 2월', '세금 일정'], check: ['2월 29일 1월 지급분 5건', '설 연휴 1월 26~28일, 2월 공휴일 없음', '2028년 3월, 4월 기한은 발표 전'] },
      '2028-january-tax-calendar': { labels: ['2028년 1월', '부가세·지급명세서'], check: ['1월 25일 2기 부가세 신고', '1월 31일 지급명세서 5건', '1월 11일 원천세 없음, 설 연휴 1월 26~28일'] },
      '2028-february-finance-calendar': { labels: ['2028년 2월', 'FOMC·금통위'], check: ['2월 FOMC 없음·첫 FOMC 1월 25~26일(잠정)', '2028년 금통위 일정 발표 전·기준금리 3.25%', '2월 29일은 윤년·화요일'] },
    },
  },
  '2027-housing-finance': {
    id: '2027-housing-finance',
    href: '/series/2027-housing-finance',
    badge: '2027 주거·대출',
    title: '2027년 주거·대출 가이드',
    subtitle: '주택·대출·청약·재산세를 신청·만기·전환 순서로 정리했습니다.',
    heroBig: '2027년 주거·대출,<br /><em>신청·만기·전환</em>',
    heroSub: '주택·대출·청약·재산세를 순서대로 확인하세요.',
    description:
      '2027년 1월 1일 전세대출 보증 제한과 주택연금+안심신탁, 7월·9월 재산세, 9월 30일 청약통장 전환까지. 주택·대출·청약·재산세 글을 한 곳에서 확인하세요.',
    updated: '2026-12-30',
    highlights: [
      { date: '2027년 1월 1일', label: '전세대출 보증 제한 시행', href: '/blog/2027-jeonse-loan-guarantee-restriction' },
      { date: '2027년 1월 1일', label: '주택연금+안심신탁 신청', href: '/blog/2027-housing-pension-safetrust' },
      { date: '2027년 7월 16일', label: '7월 주택 재산세 납부 시작', href: '/blog/2027-july-property-tax' },
      { date: '2027년 9월 16일', label: '9월 재산세 납부 시작', href: '/blog/2027-september-property-tax-second-half' },
      { date: '2027년 9월 30일', label: '청약통장 전환 기한', href: '/blog/2027-housing-subscription-conversion' },
    ],
    groups: [
      {
        id: 'subscription',
        title: '청약·전세',
        description: '청약통장 전환과 전세대출 보증 제한을 먼저 확인합니다.',
        slugs: [
          '2027-housing-subscription-conversion',
          '2027-jeonse-loan-guarantee-restriction',
        ],
      },
      {
        id: 'pension',
        title: '주택연금',
        description: '집을 담보로 월지급금을 받는 주택연금+안심신탁 조건입니다.',
        slugs: ['2027-housing-pension-safetrust'],
      },
      {
        id: 'property-tax',
        title: '재산세',
        description: '6월 1일 과세기준일과 7월·9월 납부 일정, 분할납부를 확인합니다.',
        slugs: ['2027-july-property-tax', '2027-september-property-tax-second-half'],
      },
      {
        id: 'calculator',
        title: '대출·세금 계산기',
        description: '대출 상환액과 취득세·재산세를 내 숫자로 계산합니다.',
        slugs: [
          'loan-calculator',
          'acquisition-tax-calculator',
          'property-tax-calculator',
        ],
      },
    ],
    cards: {
      '2027-housing-subscription-conversion': { labels: ['청약통장', '2027.9.30 기한'], check: ['전환 기한 9월 30일', '기존 실적 인정', '전환 후 1개월 3.1%'] },
      '2027-jeonse-loan-guarantee-restriction': { labels: ['1주택자', '2027.1.1 시행'], check: ['비거주 1주택자 3조건', '보증비율 70%·80%', '보증금별 한도와 대안'] },
      '2027-housing-pension-safetrust': { labels: ['수도권 1주택', '2027.1.1 신청'], check: ['수도권 담보주택·2년 실거주', '부부 모두 비수도권 이주', '주택연금 먼저 가입'] },
      '2027-july-property-tax': { labels: ['2027년 7월', '주택 재산세'], check: ['6월 1일 기준', '7월 31일 토요일 → 8월 2일', '250만 원 초과 분할납부'] },
      '2027-september-property-tax-second-half': { labels: ['2027년 9월', '재산세 후반기'], check: ['주택 나머지 1/2 + 토지', '9월 16~30일·목요일', '250만 원 초과 분할납부'] },
      'loan-calculator': { labels: ['대출', '계산기'], check: ['원금·이율·기간', '원리금균등 vs 원금균등', '월 상환액·총 이자'] },
      'acquisition-tax-calculator': { labels: ['취득세', '계산기'], check: ['취득가액·면적', '생애최초 감면', '농어촌특별세'] },
      'property-tax-calculator': { labels: ['재산세', '계산기'], check: ['공시가격', '1주택 특례세율', '6월 1일 과세기준일'] },
    },
  },
};

export const SERIES_LIST = Object.values(SERIES);

export function getSeries(seriesId) {
  return SERIES[seriesId] || null;
}

export function getSeriesPosts(seriesId) {
  const series = SERIES[seriesId];
  if (!series) return [];
  const order = new Map();
  series.groups.forEach((group, gi) => {
    group.slugs.forEach((slug, si) => order.set(slug, gi * 1000 + si));
  });
  return ALL_POSTS
    .filter((post) => post.series === seriesId)
    .map((post) => {
      const card = (series.cards && series.cards[post.slug]) || {};
      return {
        ...post,
        ...card,
        date: card.date || POST_DATES[post.slug] || series.updated,
        href: `/blog/${post.slug}`,
      };
    })
    .sort((a, b) => (order.get(a.slug) ?? 9999) - (order.get(b.slug) ?? 9999));
}

function sharedTags(post, tags) {
  return (post.tags || []).filter((tag) => tags.includes(tag));
}

function tagLabel(tag) {
  return TAG_LABELS[tag] || tag;
}

function dateValue(post) {
  return POST_DATES[post.slug] || '2026-01-01';
}

// 글 하단 자동 관련글: ① 같은 시리즈 ② 같은 태그 ③ 같은 카테고리 최신 순으로 채운다.
export function getRelatedPosts(slug, limit = 3) {
  const current = ALL_POSTS.find((post) => post.slug === slug);
  if (!current) return [];
  const currentTags = current.tags || [];
  const picked = [];
  const used = new Set([slug]);

  const push = (post, why) => {
    if (picked.length >= limit || used.has(post.slug)) return;
    used.add(post.slug);
    picked.push({ ...post, href: `/blog/${post.slug}`, why });
  };

  const series = current.series ? SERIES[current.series] : null;
  if (series) {
    const sameSeries = ALL_POSTS
      .filter((post) => post.series === current.series && post.slug !== slug)
      .sort((a, b) => {
        const diff = sharedTags(b, currentTags).length - sharedTags(a, currentTags).length;
        if (diff !== 0) return diff;
        return dateValue(b).localeCompare(dateValue(a));
      });
    for (const post of sameSeries) {
      const shared = sharedTags(post, currentTags);
      const why = shared.length > 0
        ? `${series.badge}, ${shared.slice(0, 2).map((tag) => `#${tagLabel(tag)}`).join(' ')}`
        : `${series.badge} 시리즈`;
      push(post, why);
    }
  }

  if (picked.length < limit) {
    const sameTag = ALL_POSTS
      .filter((post) => post.slug !== slug && sharedTags(post, currentTags).length > 0)
      .sort((a, b) => {
        const diff = sharedTags(b, currentTags).length - sharedTags(a, currentTags).length;
        if (diff !== 0) return diff;
        return dateValue(b).localeCompare(dateValue(a));
      });
    for (const post of sameTag) {
      const shared = sharedTags(post, currentTags);
      push(post, `#${tagLabel(shared[0])} 관련 글`);
    }
  }

  if (picked.length < limit) {
    const sameCategory = ALL_POSTS
      .filter((post) => post.slug !== slug && post.catId === current.catId)
      .sort((a, b) => dateValue(b).localeCompare(dateValue(a)));
    for (const post of sameCategory) {
      push(post, `${post.cat} 최신 글`);
    }
  }

  return picked;
}
