'use client';

export default function ContractPowerCalculator() {
  return (
    <div className="calc-box">
      <h3>계약전력은 월 사용량만으로 안전하게 계산할 수 없습니다</h3>
      <p>
        월 사용량(kWh)을 450 또는 다른 고정 시간으로 나누는 방식은 한전의 공식 계약전력 산정법이 아닙니다.
        월간 전력량만으로는 설비 용량, 동시 사용, 최대수요전력 계량 여부와 계약종별을 알 수 없어
        적정 계약전력이나 초과사용부가금을 계산할 수 없습니다. 잘못된 권고를 피하기 위해 이 계산기의
        계약전력 숫자 산출은 비활성화했습니다.
      </p>
      <p>
        준비할 자료: 전기요금 고지서의 계약종별·계약전력·계량기 종류, 사용 설비의 명판 용량(kW),
        동시에 사용할 가능성이 있는 설비, 최근 사용량 및 최대수요전력 기록(해당 계량기가 있는 경우).
        이는 상담 준비용 목록일 뿐, 설비 합계만으로 계약전력이 자동으로 정해지는 것은 아닙니다.
      </p>
      <div className="calc-breakdown">
        <span>
          <a href="https://cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00103.jsp" target="_blank" rel="noopener noreferrer">
            한전 전기 사용 신청·계약전력 산정 안내 확인
          </a>
        </span>
        <span>
          <a href="https://cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00108.jsp" target="_blank" rel="noopener noreferrer">
            한전 계약전력 변경 및 공급 관련 안내 확인
          </a>
        </span>
      </div>
      <p className="calc-note">
        실제 계약전력·시설부담금 및 초과사용부가금은 계약종별, 계량기와 약관 적용조건, 공급설비에 따라 달라집니다.
        위 공식 안내를 확인하고 관할 한전(국번 없이 123)에 문의하세요. 여기서는 특정 계약전력이나 요금 감액을 추정하지 않습니다.
      </p>
    </div>
  );
}
