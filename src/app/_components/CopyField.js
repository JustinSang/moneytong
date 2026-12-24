'use client';
import { useState } from 'react';

// 주소를 한 번에 복사하는 작은 버튼. 클립보드 API가 막힌 환경에서는 직접 복사할 수 있게 값을 보여준다.
export default function CopyField({ value, label = '주소 복사', className = '' }) {
  const [copied, setCopied] = useState(false);

  async function handleCopy() {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(value);
        setCopied(true);
        setTimeout(() => setCopied(false), 2000);
        return;
      }
      throw new Error('clipboard unavailable');
    } catch (e) {
      window.prompt('아래 주소를 길게 눌러 복사해 주세요.', value);
    }
  }

  return (
    <button type="button" onClick={handleCopy} aria-live="polite" data-copy-value={value} className={className}>
      {copied ? '✅ 복사됨' : `📋 ${label}`}
    </button>
  );
}
