export function calculateLoan({ man, rate, years }) {
  if ([man, rate, years].some((value) => String(value ?? '').trim() === '')) {
    return { msg: '대출원금, 연이율과 상환기간을 모두 입력해 주세요. 무이자라면 이율에 0을 입력하세요.' };
  }

  const principal = Number(man) * 10000;
  const annual = Number(rate);
  const y = Number(years);
  const n = y * 12;
  if (!Number.isSafeInteger(principal) || principal <= 0 ||
      !Number.isFinite(annual) || annual < 0 ||
      !Number.isSafeInteger(y) || y <= 0 || !Number.isSafeInteger(n)) {
    return { msg: '원금은 0보다 큰 금액, 이율은 0 이상의 숫자, 기간은 1년 이상의 정수로 입력해 주세요.' };
  }

  const r = annual / 100 / 12;
  const monthly = r === 0 ? principal / n : principal * r / -Math.expm1(-n * Math.log1p(r));
  const m = Math.round(monthly);
  const total = Math.round(monthly * n);
  if (!Number.isSafeInteger(m) || !Number.isSafeInteger(total)) {
    return { msg: '계산할 수 있는 범위를 벗어났습니다. 입력값을 확인해 주세요.' };
  }
  return { m, total, interest: total - principal, n };
}
