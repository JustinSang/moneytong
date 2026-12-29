'use client';
import { useState } from 'react';

// 간편 월 실수령액 추정기 — 보험료는 2027년 1월분 요율(기본) 또는 2026년 요율을 적용하고, 소득세에는 단순 연간 모형을 적용합니다.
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

// 2027년 1월분: 국민연금 근로자 5.0%(총 10%), 건강보험 3.595%(7.19% 동결), 장기요양 건강보험료의 13.90%(총 0.9994%), 고용보험 1.0%(실업급여 2.0%).
// 2027년 7월 이후 국민연금 기준소득월액 상·하한은 고시 전이어서 2026년 7월~2027년 6월 기준 상한 659만 원을 적용합니다.
// 2026년: 국민연금 4.75%(1~6월 상한 637만 원, 7~12월 상한 659만 원 6개월씩 월평균), 장기요양 13.14%, 고용보험 0.9%(실업급여 1.8%).
const RATES = {
  '2027': {
    label: '2027년 1월분',
    rateText: '국민연금 5.0% · 건강보험 3.595% · 장기요양 13.90% · 고용보험 1.0%',
    pensionLabel: '국민연금 (2027년 5.0%·상한 659만 원 기준)',
    healthLabel: '건강보험 (3.595%, 7.19% 동결)',
    careLabel: '장기요양보험 (건강보험료의 13.90%)',
    employLabel: '고용보험 (1.0%)',
  },
  '2026': {
    label: '2026년',
    rateText: '국민연금 4.75% · 건강보험 3.595% · 장기요양 13.14% · 고용보험 0.9%',
    pensionLabel: '국민연금 (2026년 4.75%·상한 구간 월평균)',
    healthLabel: '건강보험 (3.595%)',
    careLabel: '장기요양보험 (건강보험료의 13.14%)',
    employLabel: '고용보험 (0.9%)',
  },
};

export default function SalaryCalculator() {
  const [man, setMan] = useState('');       // 연봉(만원)
  const [dependents, setDependents] = useState('0'); // 부양가족(본인 제외)
  const [taxFree, setTaxFree] = useState('20'); // 월 비과세(만원)
  const [year, setYear] = useState('2027'); // 기본 2027년 1월분, 보조 2026년
  const [out, setOut] = useState(null);

  function estimate(yearKey) {
    const annual = Math.max(0, parseInt(man || '0', 10)) * 10000;
    if (!annual) return { msg: '연봉(만원)을 입력해 주세요.' };
    const dep = Math.max(0, parseInt(dependents || '0', 10) || 0);
    const monthlyPay = Math.round(annual / 12);
    const monthlyFree = Math.min(monthlyPay, Math.max(0, parseInt(taxFree || '0', 10) || 0) * 10000);
    const taxable = Math.max(0, monthlyPay - monthlyFree); // 보수월액(과세)

    // 연봉을 균등 월급으로 단순화한 월평균 보험료 추정.
    let pension;
    let care;
    if (yearKey === '2026') {
      // 2026 국민연금 상한은 1~6월 637만원, 7~12월 659만원.
      const pensionJanJun = Math.round(Math.min(taxable, 6370000) * 0.0475);
      const pensionJulDec = Math.round(Math.min(taxable, 6590000) * 0.0475);
      pension = Math.round((pensionJanJun * 6 + pensionJulDec * 6) / 12);
      care = Math.round(Math.round(taxable * 0.03595) * 0.1314);
    } else {
      pension = Math.round(Math.min(taxable, 6590000) * 0.05);
      care = Math.round(Math.round(taxable * 0.03595) * 0.1390);
    }
    const health = Math.round(taxable * 0.03595);
    const employ = Math.round(taxable * (yearKey === '2026' ? 0.009 : 0.010));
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
    return {
      year: yearKey,
      monthlyPay: roundEstimate(monthlyPay),
      pension: roundEstimate(pension),
      health: roundEstimate(health),
      care: roundEstimate(care),
      employ: roundEstimate(employ),
      incomeTaxM: roundEstimate(incomeTaxM),
      localTax: roundEstimate(localTax),
      net: roundEstimate(net),
    };
  }

  function run() {
    setOut(estimate(year));
  }

  function pickYear(next) {
    setYear(next);
    if (out && out.net != null) setOut(estimate(next));
  }

  const active = RATES[year] || RATES['2027'];
  const applied = out && out.net != null ? RATES[out.year] || RATES['2027'] : active;

  return (
    <div className="calc-box">
      <div className="calc-toggle" role="group" aria-label="보험료율 적용 연도 선택">
        <button type="button" className={year === '2027' ? 'active' : ''} aria-pressed={year === '2027'} onClick={() => pickYear('2027')}>2027년 1월분 (기본)</button>
        <button type="button" className={year === '2026' ? 'active' : ''} aria-pressed={year === '2026'} onClick={() => pickYear('2026')}>2026년</button>
      </div>
      <p className="calc-toggle-note">적용 요율 — {active.label}: {active.rateText}</p>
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
            <span className="calc-rate">적용 요율 <b>{applied.label}</b> — {applied.rateText}</span>
            <span>월 세전 급여 (연봉의 월평균) <b>약 {out.monthlyPay.toLocaleString()}원</b></span>
            <span>{applied.pensionLabel} <b>−약 {out.pension.toLocaleString()}원</b></span>
            <span>{applied.healthLabel} <b>−약 {out.health.toLocaleString()}원</b></span>
            <span>{applied.careLabel} <b>−약 {out.care.toLocaleString()}원</b></span>
            <span>{applied.employLabel} <b>−약 {out.employ.toLocaleString()}원</b></span>
            <span>소득세·지방소득세 (간편 모형) <b>−약 {(out.incomeTaxM + out.localTax).toLocaleString()}원</b></span>
            <span className="calc-total">월 실수령액 간편 추정 ({applied.label}) <b>약 {out.net.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 결과는 1,000원 단위로 반올림한 <b>참고용 추정치</b>이며, 반올림 때문에 표시 항목 합계와 총액이 일치하지 않을 수 있습니다. 기본값은 2027년 1월분 요율(국민연금 5.0%·건강보험 3.595%·장기요양 13.90%·고용보험 1.0%)이고, 2026년 모드로 전환하면 2026년 요율(국민연금 4.75%, 1~6월 상한 637만 원·7~12월 상한 659만 원 6개월씩 적용, 장기요양 13.14%, 고용보험 0.9%)로 다시 계산합니다. 2027년 7월 이후 국민연금 기준소득월액 상·하한은 고시 전이어서 2027년 모드에는 2026년 7월~2027년 6월 기준 상한 659만 원을 적용했습니다. 소득세 모형은 국세청 간이세액표를 그대로 구현하지 않고 실제 공제대상·가족요건·상여 지급 방식도 반영하지 않습니다. 실제 원천징수액은 급여명세서와 홈택스에서 확인하세요.
      </p>
    </div>
  );
}
