import test from 'node:test';
import assert from 'node:assert/strict';
import { calculateLoan } from '../src/app/_components/loan-math.mjs';

test('빈 이율과 명시적 0%를 구별한다', () => {
  assert.match(calculateLoan({man:'10000', rate:'', years:'30'}).msg, /모두 입력/);
  assert.match(calculateLoan({man:'10000', rate:' ', years:'30'}).msg, /모두 입력/);
  assert.deepEqual(calculateLoan({man:'1200', rate:'0', years:'1'}), {m:1000000,total:12000000,interest:0,n:12});
});

test('표준 사례와 0에 가까운 이율 계산', () => {
  assert.deepEqual(calculateLoan({man:'10000', rate:'3', years:'30'}), {m:421604,total:151777452,interest:51777452,n:360});
  const tiny = calculateLoan({man:'1200', rate:'0.000000001', years:'1'});
  assert.equal(tiny.m, 1000000);
  assert.equal(tiny.interest, 0);
});

test('원금은 소수점 만원도 원 단위로 처리한다', () => {
  assert.deepEqual(calculateLoan({man:'1.5', rate:'0', years:'1'}), {m:1250,total:15000,interest:0,n:12});
});

test('음수, 0 원금, 소수 기간, 무한대, 너무 큰 값은 계산하지 않는다', () => {
  for (const input of [
    {man:'-1',rate:'3',years:'1'}, {man:'0',rate:'3',years:'1'},
    {man:'1',rate:'-1',years:'1'}, {man:'1',rate:'3',years:'1.5'},
    {man:'1',rate:'Infinity',years:'1'}, {man:'1e100',rate:'3',years:'1'},
    {man:'1',rate:'1e308',years:'1'}, {man:'1',rate:'3',years:'0'},
  ]) assert.ok(calculateLoan(input).msg, JSON.stringify(input));
});

test('반올림은 표시 전 전체 합계에 적용해 무이자 총이자가 음수가 되지 않는다', () => {
  assert.deepEqual(calculateLoan({man:'0.0001',rate:'0',years:'1'}), {m:0,total:1,interest:0,n:12});
});
