'use client';
import { useState } from 'react';

// Scenario estimator only: public tariff rates are for the defined government-member-card scope.
// Apartment/private-provider prices and gasoline prices are user-supplied assumptions.
const PUBLIC_RATES = {
  public_slow: { label: '기후부 운영·협약 공공 충전기 회원카드: 30kW 미만', rate: 295.0 },
  public_fast: { label: '기후부 운영·협약 공공 충전기 회원카드: 50~100kW 미만', rate: 325.6 },
  public_ultrafast: { label: '기후부 운영·협약 공공 충전기 회원카드: 200kW 이상', rate: 393.1 },
  custom: { label: '아파트·민간 사업자 등 실제 단가 직접 입력', rate: null },
};

export default function EvChargingCalculator() {
  const [distance, setDistance] = useState('1500');
  const [efficiency, setEfficiency] = useState('5.0');
  const [pattern, setPattern] = useState('public_fast');
  const [customRate, setCustomRate] = useState('');
  const [fuelPrice, setFuelPrice] = useState('1650');
  const [fuelEfficiency, setFuelEfficiency] = useState('13.0');
  const [out, setOut] = useState(null);

  function run() {
    const dist = Number(distance);
    const eff = Number(efficiency);
    const rate = pattern === 'custom' ? Number(customRate) : PUBLIC_RATES[pattern]?.rate;
    const petrol = Number(fuelPrice);
    const petrolEfficiency = Number(fuelEfficiency);

    if (!Number.isFinite(dist) || dist <= 0 || !Number.isFinite(eff) || eff <= 0) {
      setOut({ msg: '월 주행거리와 전비에 0보다 큰 숫자를 입력해 주세요.' });
      return;
    }
    if (!Number.isFinite(rate) || rate <= 0) {
      setOut({ msg: '선택한 충전 환경의 실제 단가(원/kWh)를 입력해 주세요.' });
      return;
    }
    if (!Number.isFinite(petrol) || petrol < 0 || !Number.isFinite(petrolEfficiency) || petrolEfficiency <= 0) {
      setOut({ msg: '비교에 사용할 휘발유 가격과 연비를 확인해 주세요.' });
      return;
    }

    // Simple scenario: distance / vehicle efficiency, then energy × user-selected unit price.
    // Charging losses, other fees, subscription terms and card discounts are deliberately not estimated.
    const monthlyKwh = Math.round((dist / eff) * 10) / 10;
    const chargingCost = Math.round(monthlyKwh * rate);
    const gasolineLiters = dist / petrolEfficiency;
    const gasolineCost = Math.round(gasolineLiters * petrol);
    const monthlyDifference = gasolineCost - chargingCost;

    setOut({
      dist,
      eff,
      rate,
      monthlyKwh,
      chargingCost,
      gasolineLiters,
      gasolineCost,
      monthlyDifference,
      annualDifference: monthlyDifference * 12,
      patternLabel: PUBLIC_RATES[pattern].label,
      petrol,
      petrolEfficiency,
    });
  }

  return (
    <div className="calc-box">
      <label>
        월 예상 주행거리 (km)
        <input type="number" min="1" step="100" value={distance} onChange={(e) => setDistance(e.target.value)} placeholder="예: 1500" />
      </label>
      <label>
        차량 전비 (km/kWh)
        <input type="number" min="0.1" step="0.1" value={efficiency} onChange={(e) => setEfficiency(e.target.value)} placeholder="차량 표시·실측값 입력" />
      </label>
      <label>
        충전 단가 기준
        <select value={pattern} onChange={(e) => setPattern(e.target.value)}>
          {Object.entries(PUBLIC_RATES).map(([key, item]) => (
            <option key={key} value={key}>{item.label}{item.rate ? ` (${item.rate}원/kWh)` : ''}</option>
          ))}
        </select>
      </label>
      {pattern === 'custom' && (
        <label>
          실제 충전 단가 (원/kWh)
          <input type="number" min="0.1" step="0.1" value={customRate} onChange={(e) => setCustomRate(e.target.value)} placeholder="충전기·사업자 앱의 표시 단가" />
        </label>
      )}
      <label>
        비교용 휘발유 단가 가정 (원/L)
        <input type="number" min="0" step="1" value={fuelPrice} onChange={(e) => setFuelPrice(e.target.value)} />
      </label>
      <label>
        비교용 가솔린 차량 연비 가정 (km/L)
        <input type="number" min="0.1" step="0.1" value={fuelEfficiency} onChange={(e) => setFuelEfficiency(e.target.value)} />
      </label>
      <button type="button" onClick={run}>시나리오 계산하기</button>
      <div className="calc-out">
        {out == null && '주행거리·전비와 실제 충전 단가를 선택하면 단순 비용 시나리오를 계산합니다.'}
        {out && out.msg}
        {out && out.chargingCost != null && (
          <div className="calc-breakdown">
            <span>필요 전력량 (주행거리를 전비로 나눈 값)<b>{out.monthlyKwh.toLocaleString()}kWh</b></span>
            <span>충전 단가 가정 ({out.rate.toLocaleString()}원/kWh)<b>{out.chargingCost.toLocaleString()}원/월</b></span>
            <span>비교용 가솔린 비용 가정 ({out.petrol.toLocaleString()}원/L · {out.petrolEfficiency}km/L)<b>{out.gasolineCost.toLocaleString()}원/월</b></span>
            <span className="calc-total">가솔린 시나리오와의 차이<b>{Math.abs(out.monthlyDifference).toLocaleString()}원/월 {out.monthlyDifference >= 0 ? '차이만큼 낮음' : '차이만큼 높음'}</b></span>
            <span>같은 가정을 12개월 적용한 차이<b>{Math.abs(out.annualDifference).toLocaleString()}원/년</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 단순 시나리오입니다: 월 주행거리를 차량 전비로 나눈 뒤 입력한 kWh 단가를 곱해 계산하며 충전손실, 실제 계량량, 사업자·비회원·로밍 요금, 구독료와 할인은 반영하지 않습니다. 공공 단가는 정부 운영·협약 충전기에서 기후부 회원카드로 결제하는 적용범위의 예시입니다. 아파트·민간 충전은 실제 표시 단가를 직접 입력하세요. 휘발유 가격과 연비도 사용자가 입력한 비교 가정이며, 현재 평균가격이나 유지비 절감 보장이 아닙니다. 요금 적용조건은 <a href="https://www.mcee.go.kr/m/mob/board/read.do?boardId=1874650&boardMasterId=939&menuId=156" target="_blank" rel="noopener noreferrer">기후에너지환경부 안내</a>와 현장 사업자 가격표에서 확인하세요.
      </p>
    </div>
  );
}
