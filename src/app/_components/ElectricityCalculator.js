'use client';
import { useState } from 'react';
import { calculateResidentialElectricity } from './electricity-math.mjs';

// 주택용 저압 전기요금 단순 참고 계산기. 요금표 기준일과 변동 항목은 한전에서 재확인.
//  · 기본요금(원/호): 200kWh↓ 910 / 201~400 1,600 / 400 초과 7,300 (하계는 300/450 기준)
//  · 전력량요금(원/kWh): 1구간(~200) 120.0 / 2구간(201~400) 214.6 / 3구간(400↑) 307.3
//  · 하계(7~8월)·동계(12~2월) 월 1,000kWh 초과분: 슈퍼유저 736.2원/kWh(한전 전기공급약관 별표 1)
//  · 기후환경요금 9.0원/kWh · 연료비조정요금 5.0원/kWh(전 사용량, 분기 변동)
//  · 부가가치세 10% · 전력산업기반기금 2.7%(전기사업법 시행령 제36조; 10원 미만 절사 가정)
// 주의: 기본요금/단가, 조정액과 절사 순서는 실제 고지서의 계약·적용 요금과 다를 수 있음.
export default function ElectricityCalculator() {
  const [kwh, setKwh] = useState('');
  const [season, setSeason] = useState('summer');
  const [out, setOut] = useState(null);

  function run() {
    setOut(calculateResidentialElectricity({ kwh, season }));
  }

  return (
    <div className="calc-box">
      <label>
        적용 구간
        <select value={season} onChange={(e) => setSeason(e.target.value)}>
          <option value="summer">하계 7~8월 (300/450kWh 구간)</option>
          <option value="winter">동계 12~2월 (200/400kWh 구간)</option>
          <option value="other">봄·가을 (200/400kWh 구간)</option>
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
            <span>전력량요금 (누진 {out.superuserKwh > 0 ? '1,000kWh 이하' : out.topTier}) <b>{out.regularEnergy.toLocaleString()}원</b></span>
            {out.superuserKwh > 0 && (
              <span>1,000kWh 초과 슈퍼유저 요금 ({out.superuserKwh.toLocaleString()}kWh × 736.2원) <b>{out.superuserCharge.toLocaleString()}원</b></span>
            )}
            <span>기후환경 + 연료비조정 <b>{(out.climate + out.fuel).toLocaleString()}원</b></span>
            <span>부가세 10% + 전력산업기반기금 2.7% <b>{(out.vat + out.fund).toLocaleString()}원</b></span>
            <span className="calc-total">예상 청구금액 <b>{out.total.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 주택용 저압의 참고 시나리오입니다. 120.0/214.6/307.3원 단가, 기본요금, 기후환경요금 9원 및 연료비조정액 5원은 이 계산기의 고정 가정이며 2026년 현재 적용 요율을 보증하지 않습니다. 여름(7~8월)과 겨울(12~2월)에 월 1,000kWh를 넘으면 초과분에 한전 전기공급약관 별표 1의 슈퍼유저 단가 736.2원/kWh를 적용했습니다(2026-12-30 확인). 분기 조정액, 최신 요금표, 계절이 바뀌는 검침기간, 할인·절사·아파트 계약방식에 따라 실제 청구액과 다르며 에어컨만의 비용도 아닙니다. 전력산업기반기금 2.7%는 <a href="https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lspttninfSeq=118786" target="_blank" rel="noopener noreferrer">전기사업법 시행령 제36조</a> 기준입니다. 요금표와 실제 청구액은 <a href="https://cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00401.jsp" target="_blank" rel="noopener noreferrer">한전 전기공급약관 별표 1</a>, <a href="https://cyber.kepco.co.kr" target="_blank" rel="noopener noreferrer">한전 사이버지점</a> 또는 한전:ON에서 확인하세요.
      </p>
    </div>
  );
}
