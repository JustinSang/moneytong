'use client';
import { useState } from 'react';

// 퇴직금 간편 추정기 — 실제 3개월 임금·일수·임금항목을 받지 않으므로 법정액을 재현하지 않습니다.
const roundToThousand = (amount) => Math.round(amount / 1000) * 1000;
const roundToTenThousand = (amount) => Math.round(amount / 10000) * 10000;
export default function SeveranceCalculator() {
  const [man, setMan] = useState('');    // 월평균임금(만원)
  const [years, setYears] = useState(''); // 재직 연수
  const [months, setMonths] = useState(''); // 재직 개월(추가)
  const [out, setOut] = useState(null);

  function run() {
    const wage = Math.max(0, parseInt(man || '0', 10)) * 10000;
    const y = Math.max(0, parseInt(years || '0', 10));
    const mo = Math.max(0, parseInt(months || '0', 10));
    const days = y * 365 + mo * 30;
    if (!wage || days <= 0 || mo >= 12) { setOut({ msg: '월평균임금과 재직기간을 확인해 주세요. 추가 개월은 0~11로 입력하세요.' }); return; }
    const dailyWage = wage * 3 / 91.25;                 // 1일 평균임금(근사)
    const severance = Math.round(dailyWage * 30 * days / 365);
    setOut({ dailyWage: roundToThousand(dailyWage), days, severance: roundToTenThousand(severance) });
  }

  return (
    <div className="calc-box">
      <label>
        월평균임금 가정 (세전, 만원)
        <input type="number" value={man} onChange={(e) => setMan(e.target.value)} placeholder="예: 300 (= 300만원)" />
      </label>
      <label>
        재직 연수 (년)
        <input type="number" value={years} onChange={(e) => setYears(e.target.value)} placeholder="예: 3" />
      </label>
      <label>
        추가 개월 (년 단위 외 나머지)
        <input type="number" value={months} onChange={(e) => setMonths(e.target.value)} placeholder="예: 6" />
      </label>
      <button type="button" onClick={run}>퇴직금 간편 추정</button>
      <div className="calc-out">
        {out == null && '월평균임금과 재직기간을 입력하면 간편 추정치가 표시됩니다.'}
        {out && out.msg}
        {out && out.severance != null && (
          <div className="calc-breakdown">
            <span>1일 평균임금 환산치 <b>약 {out.dailyWage.toLocaleString()}원</b></span>
            <span>환산 재직일수 (1년=365일, 1개월=30일) <b>약 {out.days.toLocaleString()}일</b></span>
            <span className="calc-total">퇴직금 간편 추정액 (1만원 단위 반올림) <b>약 {out.severance.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 이 도구는 입력한 월평균임금을 3개월 임금으로 단순 환산하고, 산정기간을 91.25일·재직기간을 1년 365일 및 1개월 30일로 가정합니다. 실제 법정 산정에는 퇴직 전 3개월의 실제 임금과 실제 일수, 산입 대상 상여·연차수당, 제외기간, 통상임금과의 비교가 필요합니다. 결과는 법정 퇴직금이나 세후액이 아니며 1만원 단위로 반올림한 참고치입니다. 자세한 계산은 고용노동부 공식 계산기를 확인하세요.
      </p>
    </div>
  );
}
