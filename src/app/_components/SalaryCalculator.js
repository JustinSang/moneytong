'use client';
import { useState } from 'react';

// 간편 월 실수령액 추정기 — 보험료에는 2026 요율, 소득세에는 단순 연간 모형을 적용합니다.
// 세금은 국세청 간이세액표가 아니며 실제 급여명세서/환급액을 재현하지 않습니다.
const BRACKETS = [
  [14000000, 0.06, 0], [50000000, 0.15, 1260000], [88000000, 0.24, 5760000],
  [150000000, 0.35, 15440000], [300000000, 0.38, 19940000], [500000000, 0.40, 25940000],
  [1000000000, 0.42, 35940000], [Infinity, 0.45, 65940000],
];
function incomeTax(base) {
  for (const [cap, r, d] of BRACKETS) if (base <= cap) return Math.max(0, base * r - d);
  return 0;
}
function earnedDeduction(g) {
  let d;
  if (g <= 5000000) d = g * 0.7;
  else if (g <= 15000000) d = 3500000 + (g - 5000000) * 0.4;
  else if (g <= 45000000) d = 7500000 + (g - 15000000) * 0.15;
  else if (g <= 100000000) d = 12000000 + (g - 45000000) * 0.05;
  else d = 14750000 + (g - 100000000) * 0.02;
  return Math.min(d, 20000000);
}
function laborCredit(gross, calcTax) {
  const credit = calcTax <= 1300000 ? calcTax * 0.55 : 715000 + (calcTax - 1300000) * 0.3;
  let limit;
  if (gross <= 33000000) limit = 740000;
  else if (gross <= 70000000) limit = Math.max(660000, 740000 - (gross - 33000000) * 0.008);
  else if (gross <= 120000000) limit = Math.max(500000, 660000 - (gross - 70000000) * 0.5);
  else limit = Math.max(200000, 500000 - (gross - 120000000) * 0.5);
  return Math.min(credit, limit);
}
const roundEstimate = (amount) => Math.round(amount / 1000) * 1000;

export default function SalaryCalculator() {
  const [man, setMan] = useState('');       // 연봉(만원)
  const [dependents, setDependents] = useState('0'); // 부양가족(본인 제외)
  const [taxFree, setTaxFree] = useState('20'); // 월 비과세(만원)
  const [out, setOut] = useState(null);

  function run() {
    const annual = Math.max(0, parseInt(man || '0', 10)) * 10000;
    if (!annual) { setOut({ msg: '연봉(만원)을 입력해 주세요.' }); return; }
    const dep = Math.max(0, parseInt(dependents || '0', 10) || 0);
    const monthlyPay = Math.round(annual / 12);
    const monthlyFree = Math.min(monthlyPay, Math.max(0, parseInt(taxFree || '0', 10) || 0) * 10000);
    const taxable = Math.max(0, monthlyPay - monthlyFree); // 보수월액(과세)

    // 2026 국민연금 상한은 1~6월 637만원, 7~12월 659만원.
    // 연봉을 균등 월급으로 단순화한 월평균 보험료 추정.
    const pensionJanJun = Math.round(Math.min(taxable, 6370000) * 0.0475);
    const pensionJulDec = Math.round(Math.min(taxable, 6590000) * 0.0475);
    const pension = Math.round((pensionJanJun * 6 + pensionJulDec * 6) / 12);
    const health = Math.round(taxable * 0.03595);
    const care = Math.round(health * 0.1314);
    const employ = Math.round(taxable * 0.009);
    const insurance = pension + health + care + employ;

    // 소득세(연간 근사 → 월)
    const yearTaxable = taxable * 12;
    const earned = yearTaxable - earnedDeduction(yearTaxable);
    const personal = 1500000 * (1 + dep);
    const insDeduction = insurance * 12;
    const base = Math.max(0, earned - personal - insDeduction);
    const calcTax = incomeTax(base);
    const decided = Math.max(0, calcTax - laborCredit(yearTaxable, calcTax));
    const incomeTaxM = Math.round(decided / 12);
    const localTax = Math.round(incomeTaxM * 0.1);

    const deductTotal = insurance + incomeTaxM + localTax;
    const net = monthlyPay - deductTotal;
    setOut({
      monthlyPay: roundEstimate(monthlyPay),
      pension: roundEstimate(pension),
      health: roundEstimate(health),
      care: roundEstimate(care),
      employ: roundEstimate(employ),
      incomeTaxM: roundEstimate(incomeTaxM),
      localTax: roundEstimate(localTax),
      net: roundEstimate(net),
    });
  }

  return (
    <div className="calc-box">
      <label>
        연봉 (세전, 만원)
        <input type="number" value={man} onChange={(e) => setMan(e.target.value)} placeholder="예: 4000 (= 4,000만원)" />
      </label>
      <label>
        추가 공제대상 가족 수 (본인 제외, 간편 세금 추정용)
        <input type="number" value={dependents} onChange={(e) => setDependents(e.target.value)} placeholder="예: 0" />
      </label>
      <label>
        월 비과세액 (식대 등, 만원)
        <input type="number" value={taxFree} onChange={(e) => setTaxFree(e.target.value)} placeholder="예: 20" />
      </label>
      <button type="button" onClick={run}>월 실수령액 간편 추정</button>
      <div className="calc-out">
        {out == null && '연봉을 입력하면 월 실수령액 추정치가 표시됩니다.'}
        {out && out.msg}
        {out && out.net != null && (
          <div className="calc-breakdown">
            <span>월 세전 급여 (연봉의 월평균) <b>약 {out.monthlyPay.toLocaleString()}원</b></span>
            <span>국민연금 (상·하한 구간 월평균 추정) <b>−약 {out.pension.toLocaleString()}원</b></span>
            <span>건강보험 (3.595%) <b>−약 {out.health.toLocaleString()}원</b></span>
            <span>장기요양보험 <b>−약 {out.care.toLocaleString()}원</b></span>
            <span>고용보험 (0.9%) <b>−약 {out.employ.toLocaleString()}원</b></span>
            <span>소득세·지방소득세 (간편 모형) <b>−약 {(out.incomeTaxM + out.localTax).toLocaleString()}원</b></span>
            <span className="calc-total">월 실수령액 간편 추정 <b>약 {out.net.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 결과는 1,000원 단위로 반올림한 <b>참고용 추정치</b>이며, 반올림 때문에 표시 항목 합계와 총액이 일치하지 않을 수 있습니다. 국민연금은 2026년 1~6월 상한 637만원, 7~12월 상한 659만원을 각각 6개월 적용한 월평균으로 계산합니다. 소득세 모형은 국세청 간이세액표를 그대로 구현하지 않고 실제 공제대상·가족요건·상여 지급 방식도 반영하지 않습니다. 실제 원천징수액은 급여명세서와 홈택스에서 확인하세요.
      </p>
    </div>
  );
}
