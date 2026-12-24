'use client';
import { useState } from 'react';
import { calculateDcc } from './dcc-math.mjs';

// 해외 결제금액(외화)·환율·DCC 수수료율(3~8%)로 원화 결제 시 추가 부담을 계산한다.
export default function DccCalculator() {
  const [amount, setAmount] = useState(''); // 외화 결제금액
  const [fx, setFx] = useState('');         // 원/외화 1단위 환율
  const [rate, setRate] = useState('5');    // DCC 수수료율(%), 5%는 계산 예시 기본값
  const [out, setOut] = useState(null);

  function run() {
    setOut(calculateDcc({ amount, fx, rate }));
  }

  return (
    <div className="calc-box">
      <label>
        결제금액 (외화, 예: 달러)
        <input
          type="number"
          min="0"
          step="0.01"
          value={amount}
          onChange={(e) => { setAmount(e.target.value); setOut(null); }}
          placeholder="예: 500 (USD)"
        />
      </label>
      <label>
        적용 환율 (원/외화 1단위)
        <input
          type="number"
          min="0"
          step="0.01"
          value={fx}
          onChange={(e) => { setFx(e.target.value); setOut(null); }}
          placeholder="예: 1400 (원/달러)"
        />
      </label>
      <label>
        DCC 수수료율 (%) — 공식 범위 3~8%
        <input
          type="number"
          min="3"
          max="8"
          step="0.1"
          value={rate}
          onChange={(e) => { setRate(e.target.value); setOut(null); }}
          placeholder="예: 5 (기본값은 계산 예시)"
        />
      </label>
      <button type="button" onClick={run}>원화 결제 추가 부담 계산하기</button>
      <div className="calc-out">
        {out == null && '결제금액·환율·DCC 수수료율을 입력하면 원화 결제 시 추가 부담이 표시됩니다.'}
        {out && out.msg}
        {out && out.fee != null && (
          <div className="calc-breakdown">
            <span>현지통화 결제 환산 <b>{out.base.toLocaleString()}원</b></span>
            <span>원화 결제 추가 부담 ({out.rate}%) <b>+{out.fee.toLocaleString()}원</b></span>
            <span className="calc-total">원화 결제 환산 합계 <b>{out.total.toLocaleString()}원</b></span>
            <span>현지통화 대비 차이 <b>+{out.fee.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ DCC 수수료만 단순 계산한 가정입니다. 공식 안내 범위는 3~8%이며 카드사별 실제 수수료는 카드사에서 확인하세요(앱·약관·고객센터). 국제브랜드 수수료·카드사 해외서비스 수수료·환율 변동은 별도이며 실제 청구액과 다를 수 있습니다. 수수료율 기본값 5%는 계산 예시입니다.
      </p>
    </div>
  );
}
