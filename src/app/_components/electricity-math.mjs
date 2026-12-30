// 주택용 저압 전기요금 단순 참고 계산 — 요금표 기준일과 변동 항목은 한전에서 재확인.
//  · 기본요금(원/호): 하계 300kWh↓ 910 / 301~450 1,600 / 450 초과 7,300, 그 밖 200kWh↓ 910 / 201~400 1,600 / 400 초과 7,300
//  · 전력량요금(원/kWh): 1구간 120.0 / 2구간 214.6 / 3구간 307.3
//  · 하계(7~8월)·동계(12~2월) 월 1,000kWh 초과분: 슈퍼유저 736.2원/kWh(한전 전기공급약관 별표 1)
//  · 기후환경요금 9.0원/kWh · 연료비조정요금 5.0원/kWh(전 사용량, 분기 변동)
//  · 부가가치세 10% · 전력산업기반기금 2.7%(전기사업법 시행령 제36조; 10원 미만 절사 가정)
const BASIC = (kwh, summer) => (kwh <= (summer ? 300 : 200) ? 910 : kwh <= (summer ? 450 : 400) ? 1600 : 7300);
const SUPERUSER_RATE = 736.2;

export function calculateResidentialElectricity({ kwh, season }) {
  const u = Number.parseInt(kwh || '0', 10);
  if (!Number.isFinite(u) || u <= 0) return { msg: '한 달 사용량(kWh)을 1 이상 입력해 주세요.' };

  const summer = season === 'summer';
  const superuserSeason = summer || season === 'winter';
  const firstBreak = summer ? 300 : 200;
  const secondBreak = summer ? 450 : 400;
  const superuserKwh = superuserSeason ? Math.max(u - 1000, 0) : 0;
  const regularKwh = u - superuserKwh;
  const basic = BASIC(u, summer);
  const t1 = Math.min(regularKwh, firstBreak) * 120.0;
  const t2 = Math.min(Math.max(regularKwh - firstBreak, 0), secondBreak - firstBreak) * 214.6;
  const t3 = Math.max(regularKwh - secondBreak, 0) * 307.3;
  const regularEnergy = Math.round(t1 + t2 + t3);
  const superuserCharge = Math.round(superuserKwh * SUPERUSER_RATE);
  const energy = regularEnergy + superuserCharge;
  const climate = Math.round(u * 9.0);
  const fuel = Math.round(u * 5.0);
  const subtotal = basic + energy + climate + fuel;
  const vat = Math.round(subtotal * 0.1);
  const fund = Math.floor((subtotal * 0.027) / 10) * 10;
  const total = Math.floor((subtotal + vat + fund) / 10) * 10;
  const topTier = superuserKwh > 0 ? '슈퍼유저' : u <= firstBreak ? '1구간' : u <= secondBreak ? '2구간' : '3구간';

  return { basic, regularEnergy, superuserKwh, superuserCharge, energy, climate, fuel, subtotal, vat, fund, total, topTier, season };
}
