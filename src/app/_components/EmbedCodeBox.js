'use client';
import { useState } from 'react';
import { CALCULATORS } from '../_data/calculators';

function buildEmbedCode(slug, title) {
  const src = `https://moneytong.com/embed/${slug}?utm_source=partner&utm_medium=embed`;
  return [
    '<iframe',
    `  src="${src}"`,
    `  title="${title}"`,
    '  width="100%"',
    '  height="760"',
    '  loading="lazy"',
    '  style="border:0;max-width:100%;min-height:480px"',
    '></iframe>',
    '<script>',
    '  window.addEventListener("message", function (e) {',
    `    var f = document.querySelector('iframe[src*="/embed/${slug}"]');`,
    '    if (!f || e.source !== f.contentWindow) return;',
    '    if (typeof e.data === "number" && e.data > 0) {',
    '      f.style.height = Math.min(e.data, 2000) + "px";',
    '    }',
    '  });',
    '<' + '/script>',
  ].join('\n');
}

export default function EmbedCodeBox({ slug }) {
  const item = CALCULATORS.find((calc) => calc.slug === slug);
  const code = buildEmbedCode(slug, item ? item.name : '머니통 계산기');
  const [copied, setCopied] = useState(false);

  async function copyCode() {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(code);
      } else {
        const textarea = document.createElement('textarea');
        textarea.value = code;
        textarea.setAttribute('readonly', '');
        textarea.style.position = 'fixed';
        textarea.style.opacity = '0';
        document.body.appendChild(textarea);
        textarea.select();
        document.execCommand('copy');
        document.body.removeChild(textarea);
      }
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch (e) {
      setCopied(false);
    }
  }

  return (
    <details className="embed-code-box">
      <summary>이 계산기를 다른 곳에 붙여 넣기</summary>
      <p>
        아래 iframe 코드를 복사해 블로그·카페·홈페이지 HTML에 붙여 넣으면 머니통 계산기가 그대로 표시됩니다.
        주소 끝의 UTM 예시(<code>?utm_source=partner&amp;utm_medium=embed</code>)로 유입 경로를 구분할 수 있습니다.
      </p>
      <pre><code>{code}</code></pre>
      <div className="embed-code-actions">
        <button type="button" className="embed-code-copy" onClick={copyCode}>
          {copied ? '복사했습니다' : '코드 복사'}
        </button>
        <span className="embed-code-note">입력값은 방문자 브라우저에서만 계산되며 서버로 보내지 않습니다.</span>
      </div>
    </details>
  );
}
