// 사이트 정보구조(IA) 단일 소스 — 네비 드롭다운·홈 카테고리·아티클 탐색기가 모두 여기서 파생.
// 애드센스 YMYL 심사 기준: 2대 전문 카테고리로 압축하여 카테고리당 완성도 높은 포스팅을 집중 배치.

export const CATEGORIES = [
  {
    id: "gov-pension",
    label: "정부지원·연금복지",
    icon: "building",
    color: "blue",
    blurb: "환급·지원금·연금 제도 안내",
    posts: [
      { slug: "basic-pension", series: "2027-money-guide", tags: ["pension", "welfare"], title: "2027 기초연금: 2026년 기준연금액과 2027년 4월 개편안 비교", desc: "2026년 기준연금액 349,700원, 선정기준액과 2027년 4월 개편안(본회의 표결 전) 비교. 2027년 기준연금액은 고시 전." },
      { slug: "2027-april-basic-pension-reform", series: "2027-money-guide", tags: ["pension", "welfare"], title: "2027년 4월 기초연금 개편: 38만 원 확정일까, 4월부터 달라지는 것", desc: "2027년 4월 기초연금 개편의 확정 여부와 38만 원 수치, 시행 시점을 구분해 확인합니다." },
      { slug: "national-pension", series: "2027-money-guide", tags: ["pension"], title: "국민연금 예상수령액, 몇 살부터 얼마 받을까?", desc: "출생연도별 수령 나이, 예상액 조회, 조기와 연기연금 비교." },
      { slug: "basic-pension-deduction", series: "2027-money-guide", tags: ["pension", "welfare"], title: "기초연금 감액 피하는 소득인정액 계산법 및 공제 총정리", desc: "기본재산공제, 금융재산 공제, 국민연금 연계감액 방어 실무 팁." },
      { slug: "long-term-care-insurance", series: "2027-money-guide", tags: ["health-insurance", "welfare"], title: "2027 노인장기요양보험 등급별 재가급여 월 한도액과 본인부담", desc: "2027년 1등급 2,891,400원부터 인지지원등급 700,200원까지 재가급여 월 한도액과 15% 본인부담 참고액, 등급 판정 기준과 신청 절차를 정리했습니다." },
      { slug: "health-insurance-dependent", series: "2027-money-guide", tags: ["health-insurance"], title: "건강보험 피부양자 자격 조건 안내", desc: "소득·재산 요건과 판정 사례, 재산 과표, 임의계속가입, 신고 절차." },
      { slug: "health-insurance-refund", series: "2027-money-guide", tags: ["health-insurance"], title: "국민건강보험 본인부담상한제 환급금 조회, 신청법", desc: "2026년 상한액과 2027년 고시 전 상태, 환급금 계산과 조회·신청 방법." },
      { slug: "2027-health-insurance-rate", series: "2027-money-guide", tags: ["health-insurance", "salary"], title: "2027년 건강보험료율 7.19% 동결: 장기요양 0.9994%, 월급별 공제", desc: "건강보험료율 동결과 장기요양보험료율 인상, 직장과 지역가입자 계산 예시를 공식 자료로 확인합니다." },
      { slug: "2027-january-paystub", series: "2027-money-guide", tags: ["salary", "health-insurance", "pension"], title: "2027년 1월 월급명세서: 국민연금 10%, 장기요양 0.9994%, 얼마 더 빠지나", desc: "국민연금 10%(근로자 5%)와 장기요양 0.9994%가 1월 급여에서 얼마를 더 빼는지, 월급 300만, 400만, 500만 원 가정으로 비교합니다." },
      { slug: "work-incentive", series: "2027-money-guide", tags: ["welfare", "tax"], title: "2027 근로장려금: 최대 180/310/360만 원, 9월 신청분부터", desc: "2026년 귀속은 165/285/330만 원, 2027년 귀속 임금근로자는 2027년 9월 신청분부터. 소득과 재산 요건과 신청 일정 안내." },
      { slug: "unemployment-benefits", series: "2027-money-guide", tags: ["salary", "welfare"], title: "2027 구직급여(실업급여): 하한 68,480원, 상한 103% 연동, 금액, 수급요건, 신청 방법", desc: "2027년 1월 1일 이후 이직자 하한 68,480원과 하한의 103%로 연동되는 상한(약 70,534원, 2027년 고시로 확정), 2026년 이직자 종전 기준, 고용24 신청 안내." },
      { slug: "2027-employment-insurance-80man", series: "2027-money-guide", tags: ["salary", "welfare"], title: "2027년 고용보험 가입기준 개편: 월 60시간에서 월 보수 80만 원으로", desc: "2027년 1월 1일부터 고용보험 가입기준이 월 60시간 이상에서 월 보수 80만 원 이상으로 바뀝니다. 한 사업장 80만 원 이상은 시간과 관계없이 가입하고, 여러 곳 합산 80만 원 이상은 본인이 신청합니다. 실업급여 보험료율 2.0%, 기존 가입자 전환은 미공고입니다." },
      { slug: "2027-wage-separate-payment", series: "2027-money-guide", tags: ["salary", "welfare"], title: "2027년 임금구분지급제 확대: 민간 건설공사와 조선업 하청, 무엇이 달라지나", desc: "2027년 1월 1일부터 임금구분지급제가 민간 건설공사와 조선업 도급 사업까지 확대됩니다. 도급인은 임금비용을 구분해 매월 지급하고 수급인은 임금 외 용도로 쓰지 못합니다. 공사 금액 기준, 단계별 적용 시점, 과태료, 임금체불 진정 절차를 정리했습니다." },
      { slug: "2027-health-outpatient-300", series: "2027-money-guide", tags: ["health-insurance", "welfare"], title: "2027년 외래진료 300회 넘으면 본인부담 90%: 건강보험 시행령 개정에서 달라지는 것", desc: "2027년 1월 1일부터 연간 외래진료가 300회(종전 365회)를 넘으면 초과분은 요양급여비용 총액의 90%를 본인이 냅니다. 예외 대상과 인정 기간, 지역 가산분 본인부담 면제, 보험료 부과제척기간 3년·6년을 공식 자료로 정리했습니다." },
      { slug: "2027-january-changes", series: "2027-money-guide", tags: ["salary", "health-insurance", "tax", "pension"], title: "2027년 1월부터 달라지는 것: 월급·보험료·세금·지원금 한눈에", desc: "2027년 1월 1일부터 국민연금 10%, 고용보험 2.0%, 최저임금 10,700원, 외래진료 300회 본인부담 90%가 바뀝니다. 월급·보험료·세금·지원금과 1~2월 일정을 공식 자료와 머니통 가이드 77편으로 정리했습니다." },
      { slug: "2027-medical-expense-credit", series: "2027-money-guide", tags: ["tax", "health-insurance"], title: "2027년 연말정산 의료비 세액공제: 3% 초과분 15%, 한도와 제외 항목", desc: "2026년 귀속 연말정산 의료비 세액공제를 소득세법과 국세청 안내로 정리했습니다. 총급여 3% 초과분 15%, 일반 부양가족 연 700만 원 한도, 6세 이하·65세 이상·장애인·난임·미숙아 기준, 제외 항목과 2027년 1월 15일 간소화 일정까지." },
    ],
  },
  {
    id: "tax-calc",
    label: "세금·생활금융 계산기",
    icon: "calculator",
    color: "purple",
    blurb: "취득·재산·자동차세·연봉·대출 바로 계산",
    posts: [
      { slug: "acquisition-tax-calculator", series: "2027-housing-finance", tags: ["housing", "acquisition-tax", "calculator"], title: "취득세 계산기: 주택 취득세와 생애최초 감면 안내", desc: "입력한 가정에 따른 주택 취득세 예상액을 확인합니다.", calc: true },
      { slug: "property-tax-calculator", series: "2027-housing-finance", tags: ["housing", "property-tax", "calculator"], title: "2027년 7월 재산세 계산기: 1주택 특례 연장 가정/종료 가정", desc: "특례 연장(가정 A: 43~45%, 0.05%p 인하)과 종료(가정 B: 60%, 표준세율)로 추정. 2026년 12월 30일 기준 연장안은 필리버스터로 미처리.", calc: true },
      { slug: "car-tax-calculator", series: "2027-money-guide", tags: ["tax", "calculator"], title: "자동차세 계산기: 배기량과 차령으로 내 차 세금 계산", desc: "배기량별 세액과 차령 경감, 연납 제도를 안내합니다.", calc: true },
      { slug: "2027-car-tax-prepayment", series: "2027-money-guide", tags: ["tax", "seasonal"], title: "2027년 자동차세 연납 4.58%: 1월 16일~2월 1일, 배기량별 절감액", desc: "법정 5%가 실효 4.58%가 되는 이유와 1,600, 2,000, 2,500cc 절감액, 위택스 신청과 환급 절차를 공식 자료로 확인합니다.", calc: false },
      { slug: "2027-january-tax-calendar", series: "2027-money-guide", tags: ["tax", "seasonal"], title: "2027년 1월 세금과 신고 달력: 1월 15일 연말정산, 1월 25일 부가세, 1월 16일 자동차세 연납", desc: "국세청 세무일정과 공식 보도자료로 1월 11일 원천세, 1월 15일 간소화 개통 예정, 1월 25일 부가세, 2월 1일 간이지급명세서와 기한 연장 기준을 날짜순으로 정리합니다.", calc: false },
      { slug: "2027-productive-finance-isa", series: "2027-money-guide", tags: ["investment", "tax"], title: "생산적금융 ISA, 법은 1월 1일 시행인데 계좌는 언제 열리나: 가입 전 6가지", desc: "법률 제22152호로 2027년 1월 1일 시행. 총 2억 원, 미사용 한도 이월, 이자, 배당 비과세, 청년 소득공제와 아직 확정되지 않은 계좌 출시일, 시행령을 구분합니다.", calc: false },
      { slug: "2027-youth-future-savings-3rd", series: "2027-money-guide", tags: ["investment", "welfare"], title: "2027년 청년미래적금 3차 모집: 소득 제한 폐지, 기여금 15%, 지방 중소기업 25%, 1분기 언제 열리나", desc: "금융위원회 1, 2차 모집 결과와 2027년 예산, 법률 개정 기준. 3차 모집은 2027년 1분기 예정, 날짜는 미정입니다. 일반형 소득 요건 폐지, 우대형 15%, 지방 중소기업 25%와 월 50만 원 36개월 가정 기여금을 정리합니다.", calc: false },
      { slug: "2026-year-end-tax-refund-timing", series: "2027-money-guide", tags: ["tax", "salary"], title: "2026년 귀속 연말정산 환급, 언제 들어오나: 회사 제출 후 확인, 지연, 직접 신청", desc: "회사는 3월 10일까지 제출과 환급신청, 국세청 법정 지급기한은 4월 9일입니다. 2026년 3월 18일 조기 지급은 2025년 귀속 사례이고 2027년 일정은 미정입니다. 홈택스 지급명세서 확인, 지연 시 점검, 부도, 폐업, 임금체불 직접 신청, 5월 종합소득세 대상을 정리합니다.", calc: false },
      { slug: "2027-youth-irp-16-5", series: "2027-money-guide", tags: ["pension", "tax"], title: "2027년 청년 IRP 16.5%: 1월 1일 이후 납입분, 연금저축과 차이", desc: "2027년 1월 1일 이후 퇴직연금계좌 납입분부터 대통령령으로 정하는 청년은 소득 요건 없이 15%(지방세 포함 16.5%)가 적용됩니다. 연금저축은 제외, 2026년 납입분은 기존 공제율, 한도는 900만 원 유지입니다. 청년 범위는 시행령 확인 전이며 2026년 vs 2027년 가정 계산을 정리했습니다.", calc: false },
      { slug: "2027-regional-health-insurance-january", series: "2027-money-guide", tags: ["health-insurance"], title: "2027년 건강보험 지역가입자와 피부양자: 1월 고지서 전에 확인할 3가지", desc: "건강보험료율 7.19%, 지역 재산점수당 211.5원은 동결, 장기요양보험료율만 0.9994%(건강보험료 대비 13.90%)로 인상됩니다. 1월 고지서의 소득과 재산은 2026년 11월 반영분이 2027년 10월까지 이어지고, 자동차보험료는 2024년 2월부터 폐지됐습니다. 피부양자 소득과 재산 요건, 자격 변동 신고, 퇴사 후 임의계속가입을 공식 자료로 정리했습니다.", calc: false },
      { slug: "2027-may-comprehensive-income-tax-prep", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 5월 종합소득세 미리 준비: 3월까지 챙길 것", desc: "2026년 귀속 종합소득세 확정신고는 2027년 5월 1일~31일, 5월 31일이 월요일이라 순연 없습니다. 프리랜서 3.3%, 기타, 연금, 금융, 임대소득 신고 대상, 3월 10일 지급명세서와 3월 31일 간이지급명세서, 2027년 지급분부터 2.2% 원천징수, 분납과 성실신고까지 국세청 자료로 정리했습니다.", calc: false },
      { slug: "2027-simplified-payment-statement", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 간이지급명세서 매월 제출: 2월 말 첫 마감, 가산세·세액공제·한시 특례", desc: "2027년 1월 상용근로소득 지급분의 간이지급명세서는 3월 2일까지 제출합니다. 2월 1일 종전 반기분과 구분하고, 가산세 면제 특례와 세액공제의 서로 다른 소규모 사업자 요건을 확인합니다.", calc: false },
      { slug: "2027-march-tax-calendar", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 3월 사장님 세금 달력: 3월 2일 가상자산 명세서, 3월 10일 지급명세서, 3월 31일 법인세", desc: "2027년 3월 세무일정은 3월 2일(화) 이자와 배당 지급명세서와 가상자산 거래명세서, 3월 10일(수) 근로, 사업 지급명세서, 원천세, 연말정산 환급신청, 3월 31일(수) 12월 결산법인 법인세로 나뉩니다. 2026년 사업연도부터 법인세율은 10, 20, 22, 25%이고, 개인 가상자산 과세는 2029년으로 유예됐습니다.", calc: false },
      { slug: "2027-feb-business-status-report", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 2월 10일 사업장현황신고: 면세사업자와 주택임대, 2026귀속 달라지는 간주임대료", desc: "2026년 귀속 부가가치세 면세사업자 사업장현황신고는 2027년 2월 10일(수)이 기한입니다. 의료, 학원, 주택임대, 유튜버, 캐디, 대리운전 대상, 무실적 신고, 업종별 수입금액 검토표, 가산세와 2026년 귀속부터 기준시가 12억 원 이하 주택을 뺀 2주택 보증금 12억 원 초과 시 간주임대료 과세를 정리합니다. 2026년 귀속 이자율은 고시 확인 전입니다.", calc: false },
      { slug: "2027-midyear-leaver-year-end-tax", series: "2027-money-guide", tags: ["tax", "salary"], title: "2027년 중도퇴사와 이직자 연말정산: 퇴사한 회사에서 끝나나, 5월에 다시 신고하나", desc: "중도 퇴사자는 퇴직하는 달 급여 지급 시 회사가 연말정산, 이직자는 12월 말 최종 근무지에서 전 직장 소득을 합산합니다. 합산하지 않으면 2027년 5월 31일(월)까지 확정신고 대상이고 가산세가 붙습니다. 3월 10일 지급명세서, 전 직장 원천징수영수증 홈택스 조회, 5월로 넘어가는 경우를 구분했습니다.", calc: false },
      { slug: "2027-severance-irp-transfer", series: "2027-money-guide", tags: ["salary", "pension"], title: "2027년 퇴직금 IRP 이전, 60일 안에 옮기면 퇴직소득세 이연, 55세, 300만 원 예외", desc: "2022년 4월 14일부터 회사는 퇴직금을 원칙적으로 근로자가 지정한 IRP 계좌로 지급합니다. 55세 이후 퇴직, 300만 원 이하 등은 예외입니다. 일반계좌로 받았다면 퇴직금을 지급받은 날부터 60일 안에 IRP에 넣으면 연금 외 수령 전까지 퇴직소득세가 이연되고, 이미 뗀 세금은 환급 절차가 있습니다. 2028~2030년 사외적립 의무화는 법 통과 전 추진안입니다.", calc: false },
      { slug: "2027-april-vat-prepayment", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 4월 부가가치세 예정신고와 예정고지: 4월 26일, 내가 신고인가 고지인가", desc: "2027년 1기 부가가치세 예정신고와 납부 기한은 4월 26일(월)입니다. 4월 25일이 일요일이기 때문입니다. 법인은 1~3월 실적을 예정신고하고, 개인 일반과세자와 직전 6개월 공급가액 1억 5천만 원 미만 소규모 법인은 직전 납부세액의 50%를 예정고지서로 냅니다. 예정고지는 신고가 아니라 고지서 금액을 납부하는 것이며, 실제 대상과 개별 납부기한은 고지서로 확인해야 합니다.", calc: false },
      { slug: "salary-calculator", series: "2027-money-guide", tags: ["salary", "calculator"], title: "2027 연봉 실수령액 계산기: 4대보험, 세금 공제 후 월급", desc: "2027년 1월분 국민연금 5.0%, 장기요양 13.90% 기준, 2026년 모드 전환 가능. 연봉별 실수령액 비교표와 상여금·비과세·4대보험 상한을 정리했습니다.", calc: true },
      { slug: "severance-pay-calculator", series: "2027-money-guide", tags: ["salary", "calculator"], title: "퇴직금 계산기: 3개월 평균임금 기준 예상 퇴직금", desc: "근로기준법 법정 산식 및 IRP 이전 절세 팁.", calc: true },
      { slug: "loan-calculator", series: "2027-housing-finance", tags: ["housing", "loan", "calculator"], title: "대출 계산기: 원리금균등 vs 원금균등 월 상환액과 이자", desc: "원금·이율·기간으로 월 상환액과 총이자를 계산하고, 2027년 스트레스 DSR, DSR·LTV 한도, 중도상환수수료와 대환 조건을 정리합니다.", calc: true },
      { slug: "interest-calculator", series: "2027-money-guide", tags: ["deposit", "calculator"], title: "예금 이자 계산기: 세후 수령액 안내", desc: "단리, 복리와 과세 조건에 따른 예상 이자를 확인합니다.", calc: true },
      { slug: "dcc-calculator", series: "2027-money-guide", tags: ["card", "calculator"], title: "DCC 계산기: 해외 원화 결제 3~8% 추가 부담과 현지통화 차이", desc: "결제금액, 환율, DCC 수수료율로 원화 결제 추가 부담을 계산하고, 금감원 2024·2025년 자료로 환율 구조·직구 자동결제·차단 신청·출국 전 설정을 정리합니다. 공식 범위 3~8%, 카드사별 수수료는 카드사 확인.", calc: true },
      { slug: "electricity-bill", series: "2027-money-guide", tags: ["electricity", "calculator"], title: "전기요금 계산기: 여름 에어컨·겨울 난방 누진제 3단계", desc: "여름·겨울 사용량별 한전 누진요율, 2027년 1분기 연료비조정단가, 기후환경요금, 부가세 일괄 계산.", calc: true },
      { slug: "contract-power-calculator", series: "2027-money-guide", tags: ["electricity", "calculator"], title: "상가 계약전력 계산: 환산율 산정 사례와 초과사용부가금", desc: "한전 시행세칙 환산율로 계산한 업종별 계약전력 산정 사례, 계약전력 10kW와 월 5,000kWh 초과사용부가금, 증설·감설 절차와 고지서 확인 위치를 정리합니다.", calc: true },
      { slug: "ev-charging-calculator", series: "2027-money-guide", tags: ["electricity", "calculator"], title: "전기차 충전 요금 계산기: 완속 vs 급속 vs 구독 비교", desc: "월 1,000km 기준 충전비, 회원가와 비회원가, 집 충전 비교, 충전요금 할인과 연간 유지비.", calc: true },
      { slug: "year-end-tax", series: "2027-money-guide", tags: ["tax", "salary"], title: "연말정산 환급금 극대화: 13월의 월급 절세 항목 가이드", desc: "신용카드와 체크카드 황금비율, 연금저축, IRP 세액공제 한도.", calc: false },
      { slug: "2026-year-end-tax-changes", series: "2027-money-guide", tags: ["tax", "salary"], title: "2026년 귀속 연말정산 변경사항 7가지와 2027년 일정", desc: "2026년 귀속 변경 7가지와 2027년 1월 일정표, 공제별 계산 사례, 회사 제출 서류, 간소화 확인 순서를 국세청 자료로 정리했습니다.", calc: false },
      { slug: "2027-minimum-wage", series: "2027-money-guide", tags: ["salary", "welfare"], title: "2027년 최저임금 10,700원: 월 2,236,300원, 주휴수당, 알바 계산", desc: "2027년 시급과 주휴 계산, 수습 감액, 급여명세서 점검과 미달 임금 신고를 정리합니다.", calc: false },
      { slug: "credit-card-loss-report-guide", series: "2027-money-guide", tags: ["card"], title: "신용카드를 잃어버렸다면? 60일 보상 기준과 신고 뒤 할 일", desc: "신고 전 60일은 신고 기한이 아니라 보상 검토 기간입니다. 여신전문금융업법과 현행 표준약관상 회원 부담 사유, 보상처리수수료, 이의제기와 분쟁조정 절차를 정리합니다.", calc: false },
      { slug: "2027-lunar-new-year-overseas-payment", series: "2027-money-guide", tags: ["card", "seasonal"], title: "2027년 설 연휴 해외결제: 2월 6~9일 4일 연휴, 원화 결제 3~8% 더", desc: "2027년 설날은 2월 7일(일), 설 연휴는 2월 6~9일 4일입니다. 2월 5일 연차 시 5일이지만 공휴일은 아닙니다. 해외 가맹점 원화 결제 DCC 3~8% 공식 범위, 카드별 차단, 현지통화 결제, 해외서비스 수수료 별도 확인을 정리합니다.", calc: false },
      { slug: "2027-february-bok-rate-deposit-maturity", series: "2027-money-guide", tags: ["deposit", "seasonal"], title: "2027년 2월 25일 금통위와 예금 만기: 기준금리 3.25%, 예금자보호 1억", desc: "2027년 2월 25일 한국은행 금통위는 통화정책방향 결정회의를 엽니다. 기준금리는 2026년 11월 26일 3.25%로 인상됐고, 2월 25일 결과는 아직 미정입니다. 예금 만기 전 금리, 우대조건, 예금자보호 1억 원(2025년 9월 1일 시행)을 점검하는 순서를 정리합니다.", calc: false },
      { slug: "2027-jeonse-loan-guarantee-restriction", series: "2027-housing-finance", tags: ["housing", "jeonse", "loan"], title: "2027년 전세대출 보증 제한: 비거주 1주택자, 1주택자 보증비율 70%", desc: "2027년 1월 1일 시행 예정인 전세대출 보증 제한을 정리합니다. 비거주 1주택자 3조건과 예외 5가지, 1주택자 보증비율 80%에서 70%로, 90%에서 80%로, 무주택자는 현행 그대로, 2027년 이전 대출 경과조치의 확인 상태를 구분합니다.", calc: false },
      { slug: "2027-gen5-health-insurance-conversion", series: "2027-money-guide", tags: ["health-insurance", "insurance", "seasonal"], title: "2027년 5세대 실손보험 전환: 5월 22일 마감, 3년 50% 할인", desc: "2026년 11월 23일~2027년 5월 22일, 2013년 3월 이전 약관변경(재가입) 조건이 없는 1, 2세대 실손 가입자가 5세대 보험료의 50%를 3년간 할인받습니다. 3년 후 100% 부담, 기존 특약 해지 시 할인 종료 가능성, 보험사별 접수 마감 미확인을 구분합니다.", calc: false },
      { slug: "2027-housing-pension-safetrust", series: "2027-housing-finance", tags: ["housing", "pension"], title: "2027년 주택연금+전월세 안심신탁: 수도권 집 세놓고 지방 이주", desc: "2027년 1월 1일부터 신청합니다. 수도권 담보주택, 2년 이상 실거주, 부부 모두 비수도권 이주, 저당권 방식, 주택연금 먼저 가입이 조건입니다. 월 463만 원은 8억 2,000만 원 아파트, 76세, 72세, 예치금 5억 2,000만 원 가정의 공식 예시이며, 4.35%는 공고 약정수익률입니다. 2027년 3월 월지급금 조정 여부는 미확인입니다.", calc: false },
      { slug: "2027-housing-subscription-conversion", series: "2027-housing-finance", tags: ["housing", "subscription"], title: "2027년 청약통장 전환: 9월 30일 전, 전환 즉시 3.1%", desc: "청약예금, 부금, 저축의 주택청약종합저축 전환기한이 2027년 9월 30일까지 1년 연장됐습니다. 전환은 선택이며 국민과 민영 모두 청약 가능, 기존 유형은 기존 실적 인정, 종전 가입기간을 합산해 전환 즉시 최고금리 3.1%가 적용됩니다. 9월 30일 이후 미전환 처리, 명의변경, 소득공제는 미확인입니다.", calc: false },
      { slug: "2027-april-health-insurance-settlement", series: "2027-money-guide", tags: ["health-insurance", "salary"], title: "2027년 4월 직장가입자 건강보험료 정산: 4월 급여명세서에서 달라지는 것", desc: "2027년 건강보험료율은 7.19%로 동결됐습니다. 4월 급여의 건강보험료 변화는 요율 인상이 아니라 2026년 보수총액과 기납부 보험료의 차이를 정산한 결과입니다. 2026년 사례(62% 추가 납부, 평균 218,574원, 최대 12회 분할)와 2027년 미확인 사항을 구분했습니다.", calc: false },
      { slug: "2027-may-card-point-local-voucher", series: "2027-money-guide", tags: ["card"], title: "2027년 5월 카드포인트에서 지역사랑상품권으로 전환: 2.1조 원, 9개 카드사", desc: "금융위원회는 카드포인트를 지역사랑상품권으로 바꾸는 서비스를 2027년 5월 개통 목표로 추진합니다. 현금 지급이 아니며 통합조회, 신청, 다음 날 충전 3단계입니다. 정확한 개시일, 참여 카드사, 지역별 한도, 인센티브는 확인 전입니다.", calc: false },
      { slug: "2027-july-property-tax", series: "2027-housing-finance", tags: ["housing", "property-tax"], title: "2027년 7월 주택 재산세: 6월 1일 기준, 7월 16~31일, 7월 31일 토요일", desc: "2027년 7월 주택 재산세는 6월 1일(화) 현재 소유자가 납부합니다. 7월 16일(금)~31일(토)이지만 7월 31일이 토요일이라 8월 2일(월)까지 연장됩니다. 250만 원 초과 분할납부, 20만 원 이하 조례 일괄부과, 2027년 고지액, 공시가격, 공정시장가액비율, 1세대 1주택 특례 확정 전을 정리했습니다.", calc: false },
      { slug: "2027-july-vat-final-return", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 7월 1기 부가가치세 확정신고: 7월 26일 월요일", desc: "2027년 1기 부가가치세 확정신고와 납부 기한은 7월 26일(월)입니다. 7월 25일이 일요일이기 때문입니다. 개인 일반 1~6월, 법인 예정고지 대상 1~6월, 미대상 4~6월, 간이과세자 원칙 1월, 예외 7월, 4월 예정고지 기납부세액, 법정 환급 30일, 조기 15일과 2027년 미확인 사항을 정리했습니다.", calc: false },
      { slug: "2027-june-fomc-exchange-rate", series: "2027-money-guide", tags: ["exchange", "finance"], title: "2027년 6월 FOMC, 원/달러 환율: 6월 8~9일, 한은 5월 27일", desc: "2027년 6월 FOMC는 6월 8~9일(미국 시간), 성명은 한국시간 6월 10일 오전 3시입니다. 한국은행 기준금리 결정회의는 5월 27일, 7월 15일이고 6월에는 없습니다. 현행 기준금리 3.25%(2026년 11월 26일)와 환전 비용 가정 계산을 정리하고, 금리와 환율 전망은 다루지 않습니다.", calc: false },
      { slug: "2027-july-national-pension-standard-income", series: "2027-money-guide", tags: ["pension", "salary"], title: "2027년 7월 국민연금 기준소득월액: 보험료율 10%, 7월은 기준 변경", desc: "2027년 국민연금 보험료율 10%는 1월부터 적용됐고, 7월에는 기준소득월액이 바뀝니다. 2026년 7월~2027년 6월 상한 659만, 하한 41만 원과 2027년 7월 고시 전 상태, 직장 5%+5%, 지역 10% 차이, 가정 계산을 정리했습니다.", calc: false },
      { slug: "2027-august-sincerity-installment-corporate-interim", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 8월 성실신고 종합소득세 분납과 법인세 중간예납: 8월 31일, 누가 내나", desc: "2027년 8월 2일은 5월 신고분 종합소득세 분납, 8월 31일은 성실신고확인서 제출자 분납과 12월 결산법인 법인세 중간예납입니다. 개인 소득세 중간예납은 11월 30일. 1,000만 원 초과 분납 기준과 2027년 미확인 사항을 정리했습니다.", calc: false },
      { slug: "2027-september-property-tax-second-half", series: "2027-housing-finance", tags: ["housing", "property-tax"], title: "2027년 9월 재산세 후반기: 7월에 낸 1/2, 9월에 또 내나", desc: "2027년 9월 재산세는 주택분 재산세 나머지 1/2과 별도 토지분입니다. 6월 1일(화) 현재 소유자가 9월 16일(목)~30일(목)에 납부하고, 9월 30일은 목요일입니다. 250만 원 초과 시 3개월 이내 분할납부, 1세대 1주택 특례는 국회 통과 전, 지자체 고지서 확인 사항을 정리했습니다.", calc: false },
      { slug: "2027-october-vat-preliminary-notice", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 10월 2기 부가가치세 예정고지: 고지서 받는 사람과 직접 신고하는 사람", desc: "2027년 2기 예정신고와 납부는 10월 25일(월). 법인은 7~9월 실적 예정신고, 개인 일반과 직전 공급가액 1억 5천만 원 미만 소규모 법인은 2027년 1기 납부세액 50% 예정고지. 예정고지 납부기한은 고지서 확인, 1월 확정신고에서 정산.", calc: false },
      { slug: "2027-january-vat-final-return", series: "2027-money-guide", tags: ["tax", "business"], title: "2027년 1월 부가가치세 확정신고: 2026년 2기, 1월 25일 월요일", desc: "2026년 2기(2026년 7~12월) 부가가치세 확정신고와 납부 기한은 2027년 1월 25일(월)입니다. 개인 일반 7~12월, 법인은 예정신고 10~12월과 예정고지 7~12월로 갈리고, 간이과세자는 1~12월을 신고합니다. 10월 예정고지 기납부세액 차감, 분납과 신용카드 납부, 가산세, 2027년 미확인 사항을 정리했습니다.", calc: false },
      { slug: "2027-october-audit-tax-watchlist", series: "2027-money-guide", tags: ["tax"], title: "2027년 10월 국정감사 세법 개정 워치리스트: 2028년 세금은 아직 아니다", desc: "국정감사는 논의와 지적, 세법 개정은 국회 본회의 의결입니다. 2026년 사례는 국감 10월 6~27일, 정부안 9월 3일 제출, 본회의 12월 2일 의결. 2026년 12월 30일 기준 2027년 일정과 2028년 세법은 미확정이고, 2026년 지방세제 개편안은 지방세특례제한법만 본회의를 통과해 지방세법 개정안은 필리버스터로 표결 전입니다.", calc: false },
      { slug: "2027-november-year-end-tax-isa", series: "2027-money-guide", tags: ["tax"], title: "2027년 11월 연말정산 미리보기, 연금저축, ISA 만기: 12월 31일 전에 할 일", desc: "2027년 귀속 연말정산은 2028년 1~2월 정산이고, 2027년 귀속 미리보기 일정은 2026년 12월 24일 기준 미공지입니다. 12월 31일 전에 챙길 연금저축, IRP 세액공제(2026년 기준 900만 원, 16.5%, 13.2%)와 계좌별 만기인 ISA, ISA 만기 연금계좌 전환 제도를 정리했습니다.", calc: false },
      { slug: "2027-december-13th-salary-2028-paystub", series: "2027-money-guide", tags: ["tax"], title: "2027년 12월 13월의 월급, 2028년 1월 월급명세서: 최저임금, 건보료율은 이미 정해졌나", desc: "2027년 12월의 13월의 월급은 2027년 귀속 연말정산으로 2028년 1~2월에 정산되고 환급 또는 추가 납부가 될 수 있습니다. 2028년 최저임금과 건강보험료율은 2026년 12월 24일 기준 미결정(2027년 7~8월, 8~9월 결정 예정)이고, 2028년 국민연금 10.5%는 법정 일정입니다.", calc: false },
      { slug: "2027-year-end-tax-changes", series: "2027-money-guide", tags: ["tax"], title: "2027년 귀속 연말정산 변경점 3가지: 월세 1,400, 부양가족 300, 청년 IRP 15%", desc: "2026년 12월 2일 국회 본회의를 통과한 2026년 세법개정안은 2027년 1월 1일 이후 개시하는 과세기간부터 적용됩니다. 2027년 귀속 연말정산(2028년 1~2월)에서 달라지는 월세 세액공제 한도 1,400만 원, 부양가족 기본공제 소득금액 300만 원, 청년 퇴직연금(IRP) 15% 세 가지를 2026년 귀속과 비교했습니다.", calc: false },
      { slug: "2027-year-end-tax-simplified-service", series: "2027-money-guide", tags: ["tax"], title: "2027년 귀속 간소화 서비스: 2028년 1월 15일은 토요일", desc: "2028년 1월 15일은 토요일입니다. 2026년 귀속 간소화 서비스는 2027년 1월 15일(금) 개통 예정이고 공제자료는 46종(국민성장펀드 납입액 포함)입니다. 2027년 귀속 개통일은 2026년 12월 24일 기준 발표되지 않았고, 2028년 1월 14일(금), 17일(월)과 3월 10일(금)은 추정, 예상일입니다.", calc: false },
      { slug: "2028-february-tax-calendar", series: "2027-money-guide", tags: ["tax"], title: "2028년 2월 세금 일정: 2월 1일 분납, 2월 10일 신고, 2월 29일 윤년", desc: "2월 1일은 종합소득세 중간예납이 아니라 중간예납분 분납입니다. 중간예납은 2027년 11월 30일에 냈습니다. 2028년 2월은 윤년이라 2월 1일(화), 10일(목), 25일(금), 29일(화)이 모두 평일이고, 국세청 2028년 2월 페이지에는 2월 29일자 2028년 1월 지급분 간이지급명세서 등 5건만 올라와 있습니다. 2월 1일, 10일, 25일 항목은 2027년 패턴으로 예상한 일정입니다.", calc: false },
      { slug: "2028-january-tax-calendar", series: "2027-money-guide", tags: ["tax"], title: "2028년 1월 세금 달력: 1월 25일 부가세, 1월 말 지급명세서", desc: "2028년 1월 10일(월)은 2027년 12월분 ICL 원천공제, 1월 25일(화)은 2027년 2기 부가가치세 확정신고와 납부(2027년 7~12월분), 1월 31일(월)은 2027년 12월 지급분 간이지급명세서, 일용근로소득지급명세서, 용역제공자 과세자료 제출 기한입니다. 1월 11일 원천세와 인지세는 2028년 1월 페이지에 아직 없어 2027년 패턴으로 예상했고, 1월 15일 간소화 개통일은 발표되지 않았습니다. 설 연휴는 1월 26~28일입니다.", calc: false },
      { slug: "2028-february-finance-calendar", series: "2027-money-guide", tags: ["finance", "seasonal"], title: "2028년 2월 금융 일정: 2월 FOMC는 없고, 금통위는 아직", desc: "2028년 2월에는 FOMC가 없습니다. 2028년 첫 FOMC는 1월 25~26일(연준 페이지 잠정 표기)이고, 한국은행 2월 금통위는 아직 일정이 나오지 않았습니다. 2028년은 윤년이라 2월 29일이 화요일이고 설 연휴는 1월 26~28일이라 2월에는 없습니다. 국세청 2028년 2월 세무일정에는 2월 29일 지급명세서 5건만 올라와 있습니다.", calc: false },
      { slug: "2027-spring-dividend", series: "2027-money-guide", tags: ["investment", "tax"], title: "2027년 봄 배당금: 기준일·배당락일·지급일, 언제 사야 받을 수 있나", desc: "배당기준일이 2026년 12월 31일인 종목은 12월 28일까지 매수해야 하고 29일이 배당락일입니다. 2027년 봄 결산배당은 3월 주총 뒤 4월 지급 예상이며 금액과 지급일은 미공고입니다. 15.4% 원천징수와 고배당 분리과세까지 정리했습니다.", calc: false },
      { slug: "2027-registration-license-tax", series: "2027-money-guide", tags: ["tax", "seasonal"], title: "2027년 등록면허세 면허분 정기분: 1월 16일~2월 1일, 67,500원~18,000원", desc: "2027년 1월 정기분 등록면허세(면허분)는 1월 16일(토)부터 2월 1일(월)까지 냅니다. 1월 1일 기준 면허 소유자가 대상이고 세율은 1종 67,500원~5종 18,000원입니다. 신규분과 차이, 등록분 구분, 가산세, 납부 방법, 2027년 개정안 상태를 정리했습니다.", calc: false },
      { slug: "2027-median-income-livelihood", series: "2027-money-guide", tags: ["welfare"], title: "2027년 기준 중위소득과 생계급여: 1인 875,533원, 4인 2,217,563원", desc: "2027년 기준 중위소득 4인 6,929,885원(6.70% 인상), 생계급여 선정기준과 최대 급여액 1인 875,533원·4인 2,217,563원. 소득인정액 계산, 건강보험료 기준 판정, 지급일, 신청 서류, 이의신청을 공식 자료로 정리했습니다.", calc: false },
      { slug: "2027-student-loan-first-semester", series: "2027-money-guide", tags: ["welfare", "loan"], title: "2027년 1학기 학자금대출: 1월 5일 신청 시작, 금리 1.7% 동결", desc: "2027년 1학기 학자금대출은 1월 5일(화)부터 5월 19일(수)까지 신청합니다. 금리는 1.7%로 동결됐고, 취업 후 상환 생활비는 다 구간 이하 또는 라 구간 긴급생계곤란자가 대상입니다. 한도, 이자면제, 상환기준소득 3,240만 원, 가구원 동의 절차를 정리했습니다.", calc: false },
      { slug: "2027-seollal-holiday-pay", series: "2027-money-guide", tags: ["salary", "seasonal"], title: "2027년 설 연휴 알바 수당: 2월 6~9일 공휴일, 쉬면 유급휴일수당, 일하면 2.5배", desc: "2027년 설 연휴는 2월 6일(토)부터 2월 9일(화)까지 4일이고 모두 공휴일입니다. 5인 이상 사업장에서 주 15시간 이상 일하는 알바는 쉬어도 유급휴일수당을 받고, 공휴일에 일하면 시급제는 8시간 이내 2.5배, 8시간 초과분은 2배를 받습니다. 5인 미만, 대체공휴일, 휴일대체, 못 받았을 때 확인 절차를 정리했습니다.", calc: false },
      { slug: "2027-march1-holiday-pay", series: "2027-money-guide", tags: ["salary", "seasonal"], title: "2027년 3·1절 연휴 알바 수당: 월요일이라 대체공휴일 없음, 유급휴일은 3월 1일 하루", desc: "2027년 3·1절은 월요일이라 대체공휴일이 없고, 2월 27일(토)부터 3월 1일(월)까지 3일 연휴입니다. 5인 이상·주 15시간 이상 알바는 3월 1일 하루만 법정 유급휴일이라 쉬면 85,600원, 일하면 2.5배 214,000원입니다. 5인 미만과 노동절 차이도 정리했습니다.", calc: false },
      { slug: "2027-seollal-bank-atm", series: "2027-money-guide", tags: ["bank", "seasonal"], title: "2027년 설 연휴 은행과 ATM: 2월 6~9일 영업점 휴무, 이체 한도와 수수료", desc: "2027년 설 연휴는 2월 6일(토)~9일(화)이고 은행 영업점은 문을 닫습니다. 공휴일 ATM 수수료, ATM 인출·이체 한도, 인증수단별 모바일뱅킹 한도, 토스·카카오페이 간편송금 한도, 2월 10일(수) 자동이체와 세금 일정을 정리했습니다.", calc: false },
      { slug: "2027-national-scholarship-1st", series: "2027-money-guide", tags: ["welfare"], title: "2027년 1학기 국가장학금: 1차 신청 1월 7일 마감, 5구간 개편과 Ⅰ유형 금액", desc: "2027년 1학기 국가장학금 1차 신청은 2026년 11월 24일(화)부터 2027년 1월 7일(목) 오후 6시까지입니다. 2027년부터 학자금 지원구간은 가~마 5구간으로 바뀌고, Ⅰ유형은 가 구간 600만 원, 라 구간 100만 원입니다. Ⅰ유형과 다자녀 금액표, 2027년 경곗값, Ⅱ유형과 국가근로, 가구원 동의 절차를 정리했습니다.", calc: false },
      { slug: "2027-token-securities", series: "2027-money-guide", tags: ["investment", "finance"], title: "2027년 2월 4일 토큰증권 시행: 1단계에서 실제로 무엇이 열리나", desc: "2027년 2월 4일 전자증권법과 자본시장법 개정이 시행됩니다. 1단계 정책방향은 기관 전용 사모펀드와 사모사채, 비상장주식 신탁수익증권, 공모 조각투자증권의 토큰화입니다. 개인의 참여 범위와 시기, 기존 온투업과 증권형 크라우드펀딩의 차이, 미확인 감독규정을 공식 자료로 구분했습니다.", calc: false },
      { slug: "2027-data-portability-right", series: "2027-money-guide", tags: ["welfare", "card"], title: "2027년 2월 20일부터 내 정보를 다른 앱으로: 개인정보 전송요구권 민간 전 분야 확대", desc: "2027년 2월 20일부터 평균매출액 1,800억 원 초과와 100만 명 이상 정보주체 처리 기준을 채운 민간 기업에 본인전송요구권이 적용됩니다. 본인전송과 제3자전송의 차이, 신청 방법, 거절 사유 11가지, 118 신고 절차, 2021년 금융 마이데이터와의 차이를 정리했습니다.", calc: false },
    ],
  },
];

// 확장 로드맵 — 다음에 추가될 카테고리(대표님 승인 후 활성화).
export const PLANNED_CATEGORIES = [
  { id: "insurance", label: "보험·실손", icon: "shield", blurb: "실손·보험료 비교" },
  { id: "realestate", label: "부동산·청약", icon: "home", blurb: "청약·전세·대출" },
];

// 주요 글 바로가기 — 실제 존재하는 글로 연결.
export const TRENDING = [
  { label: "기초연금 34만 9천원", href: "/blog/basic-pension" },
  { label: "국민연금 예상수령액", href: "/blog/national-pension" },
  { label: "장기요양보험 등급", href: "/blog/long-term-care-insurance" },
  { label: "건보 피부양자 탈락방지", href: "/blog/health-insurance-dependent" },
  { label: "기초연금 소득공제", href: "/blog/basic-pension-deduction" },
  { label: "건보료 본인부담 환급금", href: "/blog/health-insurance-refund" },
  { label: "취득세 계산기", href: "/blog/acquisition-tax-calculator" },
  { label: "연봉 실수령액", href: "/blog/salary-calculator" },
  { label: "자동차세 연납 할인", href: "/blog/car-tax-calculator" },
];

// 외부 유입 링크(광고성 아님, 자체 무료 서비스).
export const EXTERNAL_LINKS = [];

// 파생: 전체 글(홈 탐색기·검색용). 카테고리 순서를 따름.
export const ALL_POSTS = CATEGORIES.flatMap((c) =>
  c.posts.map((p) => ({ ...p, cat: c.label, catId: c.id, color: c.color }))
);
