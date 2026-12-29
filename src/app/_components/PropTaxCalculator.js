'use client';
import { useState } from 'react';

// 주택 재산세 전용 계산기 — 2027년 7월 고지서를 두 가지 가정으로 추정한다.
//  · 과세표준 = 공시가격 × 공정시장가액비율
//      가정 A(1세대1주택 특례 연장): 43~45%(공시가 3억 이하 43, 3~6억 44, 6억 초과 45); 그 밖은 60%
//      가정 B(특례 종료): 공시가격과 무관하게 일반 비율 60%
//  · 세율(과표 기준, 누진공제 방식 = 과표×세율 − 공제):
//      표준: 6천만↓ 0.1% / ~1.5억 0.15%(−3만) / ~3억 0.25%(−18만) / 3억↑ 0.4%(−63만)
//      1주택 세율특례(공시가 9억 이하 요건): 공제 0/3만/12만/42만원
//  · 지방교육세 = 재산세 본세 × 20%   ·   도시지역분 = 과세표준 × 0.14%(도시지역)
// 검산(가정 A, 공시가 4억): 과표 1.76억(44%) → 본세 232,000원(1.76억×0.20%−120,000).
// 검산(가정 A, 공시가 6억): 과표 2.64억 → 본세 40.8만 + 도시지역분 36.96만 + 교육세 8.16만 = 85.92만.
// 검산(가정 B, 공시가 6억): 과표 3.6억 → 본세 81만 + 도시지역분 50.4만 + 교육세 16.2만 = 147.6만.
const STD = [[60000000, 0.001, 0], [150000000, 0.0015, 30000], [300000000, 0.0025, 180000], [Infinity, 0.004, 630000]];
const SPECIAL = [[60000000, 0.0005, 0], [150000000, 0.001, 30000], [300000000, 0.002, 120000], [Infinity, 0.0035, 420000]];

const MODE_NOTE = {
  A: '가정 A: 1세대 1주택 공정시장가액비율 특례(43~45%)와 세율 특례(0.05%p 인하·누진공제)가 2027년에도 이어지는 경우입니다. 2026년 12월 30일 기준 연장 법안은 국회 본회의 필리버스터로 표결 전이며, 2027년 비율은 시행령으로 따로 정해집니다.',
  B: '가정 B: 특례가 이어지지 않아 일반 공정시장가액비율 60%와 표준세율이 적용되는 경우입니다. 현행 지방세법 제111조의2는 2026년 12월 28일까지 성립한 납세의무에 한정됩니다.',
};

export default function PropTaxCalculator() {
  const [mode, setMode] = useState('A');       // A 특례 연장 가정(기본) / B 특례 종료 가정
  const [man, setMan] = useState('');          // 공시가격(만원)
  const [oneHome, setOneHome] = useState(true); // 1세대1주택 인정은 사용자가 확인
  const [urban, setUrban] = useState(true);     // 도시지역분 포함
  const [out, setOut] = useState(null);

  function pickMode(next) {
    setMode(next);
    setOut(null);
  }

  function run() {
    const gongsi = parseInt(man || '0', 10) * 10000; // 만원 → 원
    if (!Number.isFinite(gongsi) || gongsi <= 0) { setOut({ msg: '0보다 큰 공시가격(만원)을 입력해 주세요.' }); return; }
    const extended = mode === 'A' && oneHome; // 가정 A에서 1세대1주택 인정을 선택한 경우에만 특례 적용
    const ratio = extended
      ? (gongsi <= 300000000 ? 0.43 : gongsi <= 600000000 ? 0.44 : 0.45)
      : 0.60;
    const base = Math.floor(gongsi * ratio); // 과세표준
    const useRateSpecial = extended && gongsi <= 900000000; // 세율 특례의 공시가격 요건은 비율 특례와 구분
    const table = useRateSpecial ? SPECIAL : STD;
    let rate = 0, deduct = 0;
    for (const [cap, r, d] of table) { if (base <= cap) { rate = r; deduct = d; break; } }
    const main = Math.max(0, Math.floor(base * rate - deduct)); // 재산세 본세
    const edu = Math.floor(main * 0.2);                          // 지방교육세
    const urbanTax = urban ? Math.floor(base * 0.0014) : 0;      // 도시지역분
    const total = main + edu + urbanTax;
    setOut({ mode, extended, ratio, base, main, edu, urbanTax, total, useRateSpecial });
  }

  return (
    <div className="calc-box">
      <p className="calc-badge">2026년 12월 30일 기준, 1주택 특례 연장안은 필리버스터로 표결 전</p>
      <div className="calc-toggle" role="group" aria-label="2027년 재산세 가정 선택">
        <button type="button" className={mode === 'A' ? 'active' : ''} aria-pressed={mode === 'A'} onClick={() => pickMode('A')}>A 특례 연장 가정 (기본)</button>
        <button type="button" className={mode === 'B' ? 'active' : ''} aria-pressed={mode === 'B'} onClick={() => pickMode('B')}>B 특례 종료 가정</button>
      </div>
      <p className="calc-toggle-note">{MODE_NOTE[mode]}</p>
      <label>
        공시가격 (만원)
        <input type="number" value={man} onChange={(e) => setMan(e.target.value)} placeholder="예: 60000 (= 6억원)" />
      </label>
      {mode === 'A' && (
        <label className="calc-check">
          <input type="checkbox" checked={oneHome} onChange={(e) => setOneHome(e.target.checked)} />
          1세대1주택 인정 주택 (공정시장가액비율 특례·9억원 이하 세율 특례; 자격은 별도 확인)
        </label>
      )}
      <label className="calc-check">
        <input type="checkbox" checked={urban} onChange={(e) => setUrban(e.target.checked)} />
        도시지역분 포함 (도시지역 지정 여부를 확인한 뒤 선택)
      </label>
      <button type="button" onClick={run}>2027년 7월 재산세 계산하기</button>
      <div className="calc-out">
        {out == null && '공시가격을 입력하면 가정에 따른 예상 재산세가 표시됩니다.'}
        {out && out.msg}
        {out && out.total != null && (
          <div className="calc-breakdown">
            <span className="calc-rate">
              {out.mode === 'A' ? '가정 A (특례 연장)' : '가정 B (특례 종료)'}, {out.useRateSpecial ? '1주택 특례세율' : '일반 표준세율'}, 공정시장가액비율 {Math.round(out.ratio * 100)}%
            </span>
            <span>과세표준 (공정시장가액비율 {Math.round(out.ratio * 100)}%) <b>{out.base.toLocaleString()}원</b></span>
            <span>재산세 본세 <b>{out.main.toLocaleString()}원</b></span>
            {out.urbanTax > 0 && <span>도시지역분 <b>{out.urbanTax.toLocaleString()}원</b></span>}
            <span>지방교육세 <b>{out.edu.toLocaleString()}원</b></span>
            <span className="calc-total">예상 합계 <b>{out.total.toLocaleString()}원</b></span>
          </div>
        )}
      </div>
      <p className="calc-note">
        ※ 가정에 따른 추정입니다. 실제 고지는 2027년 7월 지자체 고지서로 확인하세요. 2027년 공시가격은 아직 공시 전이므로 알고 있는 가격이나 가정값을 입력하고, 2027년 공정시장가액비율은 시행령으로 따로 정해지므로 결과와 달라질 수 있습니다. 세부담상한·감면·지역자원시설세·지자체별 요건은 반영하지 않습니다. <a href="/blog/2027-july-property-tax">2027년 7월 재산세 일정·납기</a>, <a href="/blog/2027-september-property-tax-second-half">9월 후반기 납기</a>, <a href="https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032971273" target="_blank" rel="noopener noreferrer">2026 비율 규정</a>, <a href="https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1033362253" target="_blank" rel="noopener noreferrer">세율 특례 규정</a>, <a href="https://www.wetax.go.kr" target="_blank" rel="noopener noreferrer">위택스</a>
      </p>
    </div>
  );
}
