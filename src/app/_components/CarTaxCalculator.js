'use client';
import { useState } from 'react';

// 비영업용 승용차 자동차세(소유분) 계산기 — 상수는 전부 grounded(지방세법).
//  · cc당 세액: 1000cc↓ 80원 / 1600cc↓ 140원 / 1600cc↑ 200원  (배기량 전체 × 해당 단가, 누진 아님)
//  · 차령 경감: 3년차부터 매년 5%p, 최대 50%(12년↑)  →  경감율 = min(50%, 5%×(차령−2))
//  · 지방교육세 = 자동차세(차령경감 후)의 30% · 1월 연납은 지방교육세 포함 연세액에 5%×334/365 (연간 실효 약 4.58%) 단순 추정
// 검산: 2000cc·차령0 → 2000×200=400,000 + 지방교육세 120,000 = 520,000원(공식 예시와 일치).
export default function CarTaxCalculator() {
  const [cc, setCc] = useState('');
  const [age, setAge] = useState('');
  const [out, setOut] = useState(null);

  function run() {
    const disp = parseInt(cc || '0', 10);
    if (!Number.isFinite(disp) || disp <= 0) { setOut({ msg: '0보다 큰 배기량(cc)을 입력해 주세요.' }); return; }
    const age0 = parseInt(age || '0', 10);
    if (!Number.isFinite(age0) || age0 < 0) { setOut({ msg: '0 이상의 차령(년)을 입력해 주세요.' }); return; }
    const perCc = disp <= 1000 ? 80 : disp <= 1600 ? 140 : 200;
    const gross = disp * perCc;                                   // 경감 전 자동차세
    const reduceRate = age0 < 3 ? 0 : Math.min(0.5, 0.05 * (age0 - 2));
    const carTax = Math.round(gross * (1 - reduceRate));          // 경감 후 자동차세
    const eduTax = Math.round(carTax * 0.3);                      // 지방교육세 30%
    const annual = carTax + eduTax;                              // 연간 총액
    const prepay = Math.round(annual * (1 - 0.05 * (334 / 365))); // 1월 연납: 지방교육세 포함 연세액에서 2월~12월 334일 기간분 공제 추정
    setOut({ perCc, reduceRate, carTax, eduTax, annual, prepay });
  }

  return (
    <div className="calc-box">
      <label>
        배기량 (cc)
        <input type="number" value={cc} onChange={(e) => setCc(e.target.value)} placeholder="예: 1998" />
      </label>
      <label>
        차령 (최초 등록일부터 경과한 연수)
        <input type="number" value={age} onChange={(e) => setAge(e.target.value)} placeholder="예: 3 (신차는 0)" />
      </label>
      <button type="button" onClick={run}>자동차세 계산하기</button>
      <div className="calc-out">
        {out == null && '배기량과 차령을 입력하면 연간 자동차세가 표시됩니다.'}
        {out && out.msg}
        {out && out.annual != null && (
          <div className="calc-breakdown">
            <span>자동차세 (cc당 {out.perCc}원{out.reduceRate > 0 ? ` · 차령경감 ${Math.round(out.reduceRate * 100)}%` : ''}) <b>{out.carTax.toLocaleString()}원</b></span>
            <span>지방교육세 (30%) <b>{out.eduTax.toLocaleString()}원</b></span>
            <span className="calc-total">연간 합계 <b>{out.annual.toLocaleString()}원</b></span>
            <span>1월 연납 시 (연간 실효 약 4.58% 공제 추정) <b>{out.prepay.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 비영업용 승용차의 법정 표준세율 기준이며, 지방세법상 지자체 조례 가산·감면·전기/수소차 정액세 등은 반영하지 않습니다. 연납 계산은 2027년 1월 기준 기간분 단순 추정으로 실제 고지와 다를 수 있습니다. <a href="https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1026499835" target="_blank" rel="noopener noreferrer">지방세법 제127조</a> 및 위택스·관할 지자체에서 확인하세요.
      </p>
    </div>
  );
}
