'use client';
// 본문 글자 크기 — html의 루트 글자 크기(%)를 세 단계로 바꾼다.
// 지면 폭·여백·본문이 모두 rem 기준이라, 글자를 키워도 한 줄 글자 수(약 40자)가 유지된다.
import { useEffect, useState } from 'react';

const SIZES = [
  ['sm', '작게'],
  ['md', '보통'],
  ['lg', '크게'],
];

function applySize(size) {
  const root = document.documentElement;
  if (size === 'sm' || size === 'lg') root.setAttribute('data-read-size', size);
  else root.removeAttribute('data-read-size');
}

export default function ReadingTools() {
  const [size, setSize] = useState('md');

  useEffect(() => {
    let saved = 'md';
    try {
      saved = localStorage.getItem('mt-read-size') || 'md';
    } catch (e) {
      saved = 'md';
    }
    if (saved !== 'sm' && saved !== 'lg') saved = 'md';
    setSize(saved);
    applySize(saved);
  }, []);

  const choose = (next) => {
    setSize(next);
    applySize(next);
    try {
      localStorage.setItem('mt-read-size', next);
    } catch (e) {
      // 저장이 막힌 환경에서도 이번 화면에는 적용한다.
    }
  };

  return (
    <div className="read-size" role="group" aria-label="본문 글자 크기">
      <span className="read-size-label" aria-hidden="true">글자</span>
      {SIZES.map(([id, label]) => (
        <button
          key={id}
          type="button"
          className="read-size-btn"
          aria-pressed={size === id}
          onClick={() => choose(id)}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
