'use client';

export default function PrintButton() {
  return (
    <button type="button" className="checklist-print-btn" onClick={() => window.print()}>
      🖨️ 인쇄하기 · PDF로 저장
    </button>
  );
}
