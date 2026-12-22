'use client';
import { useState } from 'react';

// 주택용 저압 전기요금 단순 참고 계산기 — 요금표 기준일과 변동 항목은 한전에서 재확인.
//  · 기본요금(원/호): 200kWh↓ 910 / 201~400 1,600 / 400 초과 7,300
//  · 전력량요금(원/kWh): 1구간(~200) 120.0 / 2구간(201~400) 214.6 / 3구간(400↑) 307.3
//  · 기후환경요금 9.0원/kWh · 연료비조정요금 5.0원/kWh(전 사용량, 분기 변동)
//  · 부가가치세 10% · 전력산업기반기금 2.7%(전기사업법 시행령 제36조; 10원 미만 절사 가정)
// 주의: 기본요금/단가, 조정액과 절사 순서는 실제 고지서의 계약·적용 요금과 다를 수 있음.
const BASIC = (u, summer) => (u <= (summer ? 300 : 200) ? 910 : u <= (summer ? 450 : 400) ? 1600 : 7300);

export default function ElectricityCalculator() {
  const [kwh, setKwh] = useState('');
  const [summer, setSummer] = useState(true);
  const [out, setOut] = useState(null);

  function run() {
    const u = parseInt(kwh || '0', 10);
    if (!Number.isFinite(u) || u <= 0) { setOut({ msg: '한 달 사용량(kWh)을 1 이상 입력해 주세요.' }); return; }

    const firstBreak = summer ? 300 : 200;
    const secondBreak = summer ? 450 : 400;
    const basic = BASIC(u, summer);
    const t1 = Math.min(u, firstBreak) * 120.0;
    const t2 = Math.min(Math.max(u - firstBreak, 0), secondBreak - firstBreak) * 214.6;
    const t3 = Math.max(u - secondBreak, 0) * 307.3;
    const energy = Math.round(t1 + t2 + t3);
    const climate = Math.round(u * 9.0);
    const fuel = Math.round(u * 5.0);
    const subtotal = basic + energy + climate + fuel;      // 전기요금계
    const vat = Math.round(subtotal * 0.1);                 // 부가가치세 10%
    const fund = Math.floor((subtotal * 0.027) / 10) * 10;  // 법정 요율 2.7%, 10원 미만 절사 가정
    const total = Math.floor((subtotal + vat + fund) / 10) * 10; // 청구금액 10원 절사
    const topTier = u <= firstBreak ? '1구간' : u <= secondBreak ? '2구간' : '3구간';
    setOut({ basic, energy, climate, fuel, subtotal, vat, fund, total, topTier, summer });
  }

  return (
    <div className="calc-box">
      <label>
        적용 구간
        <select value={summer ? 'summer' : 'other'} onChange={(e) => setSummer(e.target.value === 'summer')}>
          <option value="summer">하계 7~8월 (300/450kWh 구간)</option>
          <option value="other">기타 계절 (200/400kWh 구간)</option>
        </select>
      </label>
      <label>
        한 달 사용량 (kWh)
        <input type="number" value={kwh} onChange={(e) => setKwh(e.target.value)} placeholder="예: 350 (여름 에어컨 사용 시)" />
      </label>
      <button type="button" onClick={run}>전기요금 계산하기</button>
      <div className="calc-out">
        {out == null && '한 달 사용량(kWh)을 넣으면 예상 청구금액이 표시됩니다. (검침표·한전 앱에서 확인)'}
        {out && out.msg}
        {out && out.total != null && (
          <div className="calc-breakdown">
            <span>기본요금 <b>{out.basic.toLocaleString()}원</b></span>
            <span>전력량요금 (누진 {out.topTier}) <b>{out.energy.toLocaleString()}원</b></span>
            <span>기후환경 + 연료비조정 <b>{(out.climate + out.fuel).toLocaleString()}원</b></span>
            <span>부가세 10% + 전력산업기반기금 2.7% <b>{(out.vat + out.fund).toLocaleString()}원</b></span>
            <span className="calc-total">예상 청구금액 <b>{out.total.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 주택용 저압의 참고 시나리오입니다. 120.0/214.6/307.3원 단가, 기본요금, 기후환경요금 9원 및 연료비조정액 5원은 이 계산기의 고정 가정이며 2026년 현재 적용 요율을 보증하지 않습니다. 분기 조정액, 최신 요금표, 할인·절사·아파트 계약방식에 따라 실제 청구액과 다르며 에어컨만의 비용도 아닙니다. 전력산업기반기금 2.7%는 <a href="https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lspttninfSeq=118786" target="_blank" rel="noopener noreferrer">전기사업법 시행령 제36조</a> 기준입니다. 요금표와 실제 청구액은 <a href="https://cyber.kepco.co.kr" target="_blank" rel="noopener noreferrer">한전 사이버지점</a> 또는 한전:ON에서 확인하세요.
      </p>
    </div>
  );
}
