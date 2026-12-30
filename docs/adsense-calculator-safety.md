# 계산기 광고 안전 규칙

머니통은 계산기 11종을 글 상단에 두고 있습니다. Google AdSense 정책은 계산기 화면에서 광고를 계산 UI의 일부처럼 보이게 두거나 오클릭을 유도하는 배치를 허용하지 않습니다. 이 문서는 그 위험을 피하기 위한 내부 규칙을 코드와 같은 기준으로 정리한 것입니다.

## 규칙

1. 계산 버튼, 입력칸, 결과 숫자에서 300px 안에는 광고를 두지 않습니다. 300px는 Google이 공식적으로 정한 수치가 아니라, 오클릭으로 보이지 않을 만큼 충분히 떨어뜨리기 위해 머니통이 정한 안전 여유입니다.
2. 광고는 계산기 위젯(`.calc-box`, `.calc-out`, `.calc-hero-section`) 바깥에 두고, 위젯과 시각적으로 분리된 별도 영역(`.ad-slot`)에만 렌더합니다. 위젯 내부에서는 `AdSlot`을 사용하지 않습니다.
3. 계산기형 글(`articleType: 'calculator'`)은 도입부(`position="top"`) 슬롯을 쓰지 않습니다. 계산기 위젯 바로 아래에 광고가 붙으면 결과 숫자 옆에 놓인 것처럼 보이기 때문입니다.
4. 중간(`position="mid"`) 슬롯은 계산기 섹션을 건너뛰고 설명 섹션 두 개가 지난 뒤에만 둡니다(`midAdAfterIndex` 가드).
5. 끝(`position="end"`) 슬롯은 FAQ 앞에 둡니다. 계산기 위젯과 계산 기준 설명이 모두 끝난 지점입니다.
6. 계산기와 함께 보여 주는 카드(이 계산기 설명 글, 직접 계산하기, 관련 글)는 광고가 아니라 사이트 안내이므로 위젯과 가까워도 되지만, 광고처럼 보이는 문구나 버튼 모양은 쓰지 않습니다.
7. 광고 단위는 `NEXT_PUBLIC_ADSENSE_ENABLED === 'true'`이고 해당 위치의 슬롯 환경변수가 있을 때만 렌더합니다. 꺼져 있으면 DOM을 남기지 않습니다. 자세한 스위치 순서는 플레이북 6.2절을 따릅니다.

## 코드에서 확인하는 지점

- `src/app/_components/AdSlot.js` 상단 주석에 이 규칙을 요약해 두었습니다.
- `src/app/_components/GroundedArticle.js`의 `CalculatorLayout`은 `AdSlot position="top"`을 렌더하지 않습니다. 중간 슬롯은 `midAdAfterIndex(textSections)`가 고른 설명 섹션 뒤에만 들어갑니다.
- `src/app/_components/GroundedArticle.js`의 계산기 카드(`CalculatorGuideCard`)와 글 상단 `PostCalculatorActions`는 `AdSlot`보다 먼저, 위젯 바깥에 렌더합니다.
- `src/app/_components/CalcLinks.js`는 계산기 위젯 내부 컴포넌트(`Calculator.js` 등)를 import하지 않습니다.

## 슬롯을 추가하거나 옮길 때 체크리스트

- [ ] 새 슬롯이 계산 버튼, 입력칸, 결과 숫자에서 300px 이상 떨어져 있는가
- [ ] 슬롯이 `.calc-box`, `.calc-out`, `.calc-hero-section` 내부에 들어가지 않는가
- [ ] 계산기형 글에서 위젯 바로 아래에 광고가 놓이지 않는가
- [ ] 광고 위에 "광고" 라벨이 붙고(`AdSlot` 기본값), 버튼·다운로드처럼 보이는 모양이 아닌가
- [ ] 모바일 폭(360px)에서 광고가 계산 버튼이나 결과 숫자에 겹치지 않는가
- [ ] 광고가 꺼진 기본 상태에서 빈 공간이나 레이아웃 이동이 생기지 않는가
- [ ] 변경 후 `npm run build`, `python3 scripts/growth_audit.py out`, `python3 scripts/content_audit.py out`가 모두 통과하는가
