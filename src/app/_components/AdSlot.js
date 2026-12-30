'use client';
import { useEffect, useRef } from 'react';

// 애드센스 수동 광고 단위.
// 기본은 꺼짐: NEXT_PUBLIC_ADSENSE_ENABLED가 'true'이고 해당 위치의 슬롯 ID 환경변수가
// 있을 때만 렌더한다. 꺼져 있으면 아무 DOM도 남기지 않아 빈 공간이나 CLS가 생기지 않는다.
// 슬롯 ID는 NEXT_PUBLIC_ADSENSE_SLOT_TOP / _MID / _END 로 받는다.
const ADSENSE_CLIENT = 'ca-pub-6015296958669413';
const SLOT_IDS = {
  top: process.env.NEXT_PUBLIC_ADSENSE_SLOT_TOP || '',
  mid: process.env.NEXT_PUBLIC_ADSENSE_SLOT_MID || '',
  end: process.env.NEXT_PUBLIC_ADSENSE_SLOT_END || '',
};

export default function AdSlot({ position = 'mid', className = '' }) {
  const enabled = process.env.NEXT_PUBLIC_ADSENSE_ENABLED === 'true';
  const slotId = SLOT_IDS[position] || '';
  const active = enabled && Boolean(slotId);
  const insRef = useRef(null);

  useEffect(() => {
    if (!active) return;
    try {
      window.adsbygoogle = window.adsbygoogle || [];
      window.adsbygoogle.push({});
    } catch (error) {
      // 로더가 아직 없거나 차단된 환경에서는 광고를 요청하지 않고 넘어간다.
    }
  }, [active]);

  if (!active) return null;

  return (
    <aside className={`ad-slot${className ? ` ${className}` : ''}`} aria-label="광고">
      <span className="ad-slot-label" aria-hidden="true">광고</span>
      <ins
        ref={insRef}
        className="adsbygoogle"
        style={{ display: 'block' }}
        data-ad-client={ADSENSE_CLIENT}
        data-ad-slot={slotId}
        data-ad-format="auto"
        data-full-width-responsive="true"
      />
    </aside>
  );
}
