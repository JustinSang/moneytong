'use client';
import { useEffect } from 'react';

// 부모 창에 문서 높이(숫자)만 postMessage로 보낸다.
// 가능하면 부모 origin을 확인해 그 origin으로만 보내고, 확인할 수 없으면 외부 임베드용으로 '*'를 쓴다.
function getParentOrigin() {
  try {
    const ancestors = window.location.ancestorOrigins;
    if (ancestors && ancestors.length > 0 && ancestors[0] && ancestors[0] !== 'null') {
      return ancestors[0];
    }
  } catch (e) {
    // ancestorOrigins를 지원하지 않는 브라우저
  }
  try {
    if (document.referrer) {
      const url = new URL(document.referrer);
      if (url.origin && url.origin !== 'null') return url.origin;
    }
  } catch (e) {
    // referrer 파싱 불가
  }
  return '*';
}

export default function EmbedResize() {
  useEffect(() => {
    if (window.parent === window) return undefined;

    const targetOrigin = getParentOrigin();
    let lastHeight = 0;
    let raf = 0;

    const report = () => {
      raf = 0;
      const doc = document.documentElement;
      const body = document.body;
      const height = Math.max(doc ? doc.scrollHeight : 0, body ? body.scrollHeight : 0);
      const next = Math.ceil(height);
      if (next <= 0 || next === lastHeight) return;
      lastHeight = next;
      window.parent.postMessage(next, targetOrigin);
    };

    const schedule = () => {
      if (raf) cancelAnimationFrame(raf);
      raf = requestAnimationFrame(report);
    };

    schedule();
    const timers = [setTimeout(schedule, 150), setTimeout(schedule, 600)];
    window.addEventListener('load', schedule);
    window.addEventListener('resize', schedule);

    let observer;
    if (typeof ResizeObserver !== 'undefined') {
      observer = new ResizeObserver(schedule);
      if (document.body) observer.observe(document.body);
      const root = document.querySelector('.embed-root');
      if (root) observer.observe(root);
    }
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(schedule).catch(() => {});
    }

    return () => {
      timers.forEach(clearTimeout);
      if (raf) cancelAnimationFrame(raf);
      window.removeEventListener('load', schedule);
      window.removeEventListener('resize', schedule);
      if (observer) observer.disconnect();
    };
  }, []);

  return null;
}
