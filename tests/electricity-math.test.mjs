import test from 'node:test';
import assert from 'node:assert/strict';
import { calculateResidentialElectricity } from '../src/app/_components/electricity-math.mjs';

test('ordinary summer scenario retains existing three-tier calculation', () => {
  const result = calculateResidentialElectricity({ kwh: '350', season: 'summer' });
  assert.deepEqual(result, {
    basic: 1600,
    regularEnergy: 36000 + 50 * 214.6,
    superuserKwh: 0,
    superuserCharge: 0,
    energy: 46730,
    climate: 3150,
    fuel: 1750,
    subtotal: 53230,
    vat: 5323,
    fund: 1430,
    total: 59980,
    topTier: '2구간',
    season: 'summer',
  });
});

test('exactly 1,000 kWh does not trigger the super-user unit rate', () => {
  const result = calculateResidentialElectricity({ kwh: '1000', season: 'summer' });
  assert.equal(result.superuserKwh, 0);
  assert.equal(result.superuserCharge, 0);
  assert.equal(result.regularEnergy, 237205);
  assert.equal(result.total, 291320);
});

test('summer usage above 1,000 kWh charges only the excess at 736.2 won/kWh', () => {
  const result = calculateResidentialElectricity({ kwh: '1200', season: 'summer' });
  assert.equal(result.superuserKwh, 200);
  assert.equal(result.regularEnergy, 237205);
  assert.equal(result.superuserCharge, 147240);
  assert.equal(result.energy, 384445);
  assert.equal(result.subtotal, 408545);
  assert.equal(result.total, 460430);
});

test('winter applies the same 1,000 kWh threshold with non-summer progressive tiers', () => {
  const result = calculateResidentialElectricity({ kwh: '1200', season: 'winter' });
  assert.equal(result.superuserKwh, 200);
  assert.equal(result.regularEnergy, 251300);
  assert.equal(result.superuserCharge, 147240);
  assert.equal(result.energy, 398540);
  assert.equal(result.total, 476310);
});

test('spring and autumn do not apply the seasonal super-user rate', () => {
  const result = calculateResidentialElectricity({ kwh: '1200', season: 'other' });
  assert.equal(result.superuserKwh, 0);
  assert.equal(result.regularEnergy, 312760);
  assert.equal(result.energy, 312760);
  assert.equal(result.total, 379630);
});

test('invalid and non-positive usage asks for a valid monthly kWh amount', () => {
  for (const kwh of ['', '0', '-1', 'abc']) {
    assert.match(calculateResidentialElectricity({ kwh, season: 'summer' }).msg, /1 이상/);
  }
});
