import test from 'node:test';
import assert from 'node:assert/strict';
import { calculateDcc } from '../src/app/_components/dcc-math.mjs';

test('빈 입력은 모두 입력하라고 안내한다', () => {
  for (const input of [
    { amount: '', fx: '1400', rate: '5' },
    { amount: '500', fx: '', rate: '5' },
    { amount: '500', fx: '1400', rate: '' },
    { amount: ' ', fx: '1400', rate: '5' },
    { amount: '500', fx: '1400', rate: ' ' },
  ]) assert.match(calculateDcc(input).msg, /모두 입력/, JSON.stringify(input));
});

test('표준 사례: 500달러 × 1,400원, 5% 가정', () => {
  assert.deepEqual(calculateDcc({ amount: '500', fx: '1400', rate: '5' }),
    { base: 700000, fee: 35000, total: 735000, rate: 5 });
});

test('공식 범위 경계 3%와 8%를 계산한다', () => {
  assert.deepEqual(calculateDcc({ amount: '1000', fx: '1300', rate: '3' }),
    { base: 1300000, fee: 39000, total: 1339000, rate: 3 });
  assert.deepEqual(calculateDcc({ amount: '1000', fx: '1300', rate: '8' }),
    { base: 1300000, fee: 104000, total: 1404000, rate: 8 });
});

test('소수 금액·환율·수수료율은 원 단위로 반올림한다', () => {
  assert.deepEqual(calculateDcc({ amount: '123.45', fx: '1380.5', rate: '5' }),
    { base: 170423, fee: 8521, total: 178944, rate: 5 });
  assert.deepEqual(calculateDcc({ amount: '100', fx: '1333', rate: '3' }),
    { base: 133300, fee: 3999, total: 137299, rate: 3 });
});

test('3~8% 범위 밖 수수료율은 계산하지 않는다', () => {
  for (const rate of ['2.9', '8.1', '-1', '0', '100']) {
    assert.match(calculateDcc({ amount: '500', fx: '1400', rate }).msg, /3~8%/, rate);
  }
});

test('0 이하·숫자가 아닌 금액과 환율, 너무 큰 값은 계산하지 않는다', () => {
  for (const input of [
    { amount: '0', fx: '1400', rate: '5' },
    { amount: '-1', fx: '1400', rate: '5' },
    { amount: 'abc', fx: '1400', rate: '5' },
    { amount: '500', fx: '0', rate: '5' },
    { amount: '500', fx: '-1400', rate: '5' },
    { amount: '500', fx: 'Infinity', rate: '5' },
    { amount: '1e100', fx: '1400', rate: '5' },
    { amount: '500', fx: '1e308', rate: '5' },
    { amount: '500', fx: '1400', rate: 'Infinity' },
  ]) assert.ok(calculateDcc(input).msg, JSON.stringify(input));
});

test('원화 환산액이 1원 미만이면 계산하지 않는다', () => {
  assert.match(calculateDcc({ amount: '0.001', fx: '1', rate: '5' }).msg, /1원 이상/);
});
