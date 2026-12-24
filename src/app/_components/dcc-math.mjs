// DCC(해외원화결제) 추가 부담 계산 — 순수 함수.
// · 원화 환산액 = 외화 결제금액 × 환율
// · DCC 추가 부담 = 원화 환산액 × DCC 수수료율(%)
// · 원화 결제 합계 = 원화 환산액 + DCC 추가 부담
// 3~8%는 공식 안내 범위이며 실제 카드사 수수료율은 카드사마다 다를 수 있다.
export function calculateDcc({ amount, fx, rate }) {
  if ([amount, fx, rate].some((value) => String(value ?? '').trim() === '')) {
    return { msg: '결제금액, 환율, DCC 수수료율을 모두 입력해 주세요.' };
  }
  const foreign = Number(amount);
  const fxRate = Number(fx);
  const percent = Number(rate);
  if (!Number.isFinite(foreign) || foreign <= 0 ||
      !Number.isFinite(fxRate) || fxRate <= 0) {
    return { msg: '결제금액과 환율은 0보다 큰 숫자로 입력해 주세요.' };
  }
  if (!Number.isFinite(percent) || percent < 3 || percent > 8) {
    return { msg: 'DCC 수수료율은 공식 안내 범위인 3~8% 사이로 입력해 주세요. 카드사별 실제 수수료율은 카드사에서 확인하세요.' };
  }
  const base = Math.round(foreign * fxRate);
  if (!Number.isSafeInteger(base) || base <= 0) {
    return { msg: '원화 환산액이 1원 이상이 되도록 결제금액과 환율을 입력해 주세요.' };
  }
  const fee = Math.round(base * percent / 100);
  const total = base + fee;
  if (!Number.isSafeInteger(fee) || !Number.isSafeInteger(total)) {
    return { msg: '계산할 수 있는 범위를 벗어났습니다. 입력값을 확인해 주세요.' };
  }
  return { base, fee, total, rate: percent };
}
