'use client';
import { useState } from 'react';
import { calculateLoan } from './loan-math.mjs';

// 원리금균등상환: 월상환액 = P × r / (1 − (1+r)^(-n)), 무이자면 P/n.
export default function LoanCalculator() {
  const [man, setMan] = useState('');    // 대출원금(만원)
  const [rate, setRate] = useState('');  // 연이율(%)
  const [years, setYears] = useState(''); // 기간(년)
  const [out, setOut] = useState(null);

  function run() {
    setOut(calculateLoan({ man, rate, years }));
  }

  return (
    <div className="calc-box">
      <label>
        대출원금 (만원)
        <input type="number" min="0" step="0.0001" value={man} onChange={(e) => { setMan(e.target.value); setOut(null); }} placeholder="예: 10000 (= 1억원)" />
      </label>
      <label>
        연이율 (%)
        <input type="number" min="0" step="0.01" value={rate} onChange={(e) => { setRate(e.target.value); setOut(null); }} placeholder="예: 3.5 (무이자 0)" />
      </label>
      <label>
        상환기간 (년)
        <input type="number" min="1" step="1" value={years} onChange={(e) => { setYears(e.target.value); setOut(null); }} placeholder="예: 30 (정수)" />
      </label>
      <button type="button" onClick={run}>월 상환액 계산하기</button>
      <div className="calc-out">
        {out == null && '원금·이율·기간을 입력하면 월 상환액이 표시됩니다.'}
        {out && out.msg}
        {out && out.m != null && (
          <div className="calc-breakdown">
            <span className="calc-total">월 상환액 <b>{out.m.toLocaleString()}원</b></span>
            <span>총 이자 <b>{out.interest.toLocaleString()}원</b></span>
            <span>총 상환액 (원금+이자) <b>{out.total.toLocaleString()}원</b></span>
            <span>상환 횟수 <b>{out.n}회</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 고정 금리·매월 동일한 이율의 원리금균등상환 추정값입니다. 월 상환액과 총액을 각각 원 단위로 반올림하므로 표시된 월 상환액의 합과 총액은 다를 수 있습니다. 실제 대출은 일할 계산·금리 변동·거치기간·수수료 등에 따라 달라질 수 있으니 정확한 조건은 해당 금융기관에서 확인하세요.
      </p>
    </div>
  );
}
