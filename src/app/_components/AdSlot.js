'use client';
import { useEffect, useRef } from 'react';

// 애드센스 수동 광고 단위.
// 기본은 꺼짐: NEXT_PUBLIC_ADSENSE_ENABLED가 'true'이고 해당 위치의 슬롯 ID 환경변수가
// 있을 때만 렌더한다. 꺼져 있으면 아무 DOM도 남기지 않아 빈 공간이나 CLS가 생기지 않는다.
// 슬롯 ID는 NEXT_PUBLIC_ADSENSE_SLOT_TOP / _MID / _END 로 받는다.
//
// 계산기 광고 안전 규칙(플레이북 6장 8번, docs/adsense-calculator-safety.md)
// 1. 계산 버튼, 입력칸, 결과 숫자에서 300px 안에는 광고를 두지 않는다.
// 2. 광고는 계산기 위젯(calc-box, calc-out, calc-hero-section) 바깥, 시각적으로 분리된
//    별도 영역에만 둔다. 계산기 위젯 내부에서는 이 컴포넌트를 렌더하지 않는다.
// 3. 계산기형 글은 도입부(top) 슬롯을 쓰지 않는다. 위젯 바로 아래에 광고가 붙기 때문이다.
//    중간(mid) 슬롯은 계산기 섹션을 건너뛴 설명 섹션 뒤에만, 끝(end) 슬롯은 FAQ 앞에 둔다.
// 4. 슬롯 위치를 바꾸거나 추가할 때는 위 거리와 분리 조건을 먼저 확인한다.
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
