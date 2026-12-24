# 머니통 검색·디렉터리 등재 제출 목록 (2026-12-24 기준)

이 문서는 머니통(moneytong.com)을 검색엔진·디렉터리에 등재하기 위해 확인한 채널과, 복사해서 바로 붙여넣을 수 있는 소개 문구를 정리한 것입니다. URL 응답 코드는 2026-12-24에 `curl`로 확인했고, 계정 생성·로그인이 필요한 채널은 대표님이 직접 로그인해야 합니다(대리 가입 불가).

## 1. 먼저 준비되는 것 (이번 빌드에 포함)

| 항목 | 주소 | 상태 |
| --- | --- | --- |
| llms.txt (AI 검색용 짧은 안내서, 30개 항목) | https://moneytong.com/llms.txt | 빌드에 포함, 배포 후 확인 필요 |
| llms-full.txt (전체 글 62개 + 허브, 84개 항목) | https://moneytong.com/llms-full.txt | 빌드에 포함 |
| RSS 피드 | https://moneytong.com/rss.xml | 기존 |
| 사이트맵 (77개 URL) | https://moneytong.com/sitemap.xml | 기존 + 신규 3개 |
| 2027 세금·금융 달력 허브 | https://moneytong.com/calendar/2027 | 신규 |
| 새 글 받아보기 안내 | https://moneytong.com/subscribe | 신규 |
| 계산기 위젯 안내 | https://moneytong.com/widgets | 신규 |
| 로고 이미지 (512×512 PNG) | https://moneytong.com/images/moneytong-logo-512.png | 신규 |

## 2. 등록 채널 (우선순위 순)

| 우선순위 | 채널 | 주소 | 2026-12-24 응답 | 필요한 것 | 비고 |
| --- | --- | --- | --- | --- | --- |
| 1 | Google Search Console | https://search.google.com/search-console/about | 200 | 구글 로그인 | 이미 사이트 소유 확인이 된 상태(색인 현황 6/31). sitemap 제출·URL 검사 요청에 사용 |
| 1 | 네이버 서치어드바이저 | https://searchadvisor.naver.com/ | 200 | 네이버 로그인 | 소유 확인(HTML 태그 또는 파일) 후 사이트맵·RSS 제출, 블로그/카페 영역과 별개 |
| 1 | 다음 검색등록 | https://register.search.daum.net/ | 200 | 다음/카카오 로그인 | 사이트 등록 + RSS 등록. 국내 검색 노출에 가장 빠르게 반영되는 경우가 있음 |
| 2 | Bing Webmaster Tools | https://www.bing.com/webmasters | 200 | 마이크로소프트/구글 로그인 | GSC에서 가져오기 가능. IndexNow 키 파일이 이미 공개(public/moneytong-indexnow-key.txt)되어 있음 |
| 2 | Yandex Webmaster | https://webmaster.yandex.com/ | 200 | 얀덱스 로그인 | 우선순위 낮음. 한국어 사이트라도 검색 인용에 도움 |
| 2 | IndexNow | https://indexnow.org/ | 200 | 없음(키 파일 이미 있음) | `npm run ping-indexnow`로 새 글 발행 시 Bing·Yandex에 즉시 통보 |
| 3 | llms.txt 디렉터리 | https://directory.llmstxt.cloud/submit | 200 | 없음(무료 "Join") | llms.txt를 공개한 사이트 4,324개를 모은 디렉터리. llms.txt 배포 후 URL 제출 |
| 3 | llms.txt directory (llmstxt.site) | https://www.llmstxt.site/ | 200 | 없음("Add yours now") | llms.txt 위치를 모은 목록 |
| 3 | Feedly (피드 검색 노출) | https://feedly.com/i/discover | 200 | 없음 | RSS 주소를 넣으면 피드로 잡힘. 별도 등록 절차 없이 RSS 공개만으로 노출 |
| 3 | Inoreader | https://www.inoreader.com/ | 200 | 없음 | RSS 공개만으로 구독 가능 |

확인 결과 403(봇 차단)으로 응답한 곳: news.hada.io, producthunt.com, alternativeto.net. 사람이 브라우저로는 열리지만 금융 정보 사이트와 적합하지 않아 목록에서 뺐습니다. `llmstxt.directory`는 연결에 실패(응답 없음)해 제외했습니다.

## 3. 등록하지 않는 곳

SaaS 디렉터리(Product Hunt, AlternativeTo 등)는 머니통처럼 "정보·계산기" 사이트에 맞지 않고, 외국어 디렉터리에 한국어 사이트를 넣어도 유입이 거의 없습니다. 유료 등재(Feedspot 유료 플랜 등)와 백링크 구매도 하지 않습니다. 카페·커뮤니티 홍보는 각 커뮤니티의 자체 홍보 규칙을 확인한 뒤에만 검토합니다.

## 4. 리스팅 키트 (복사해서 붙여넣기)

- 사이트 이름: 머니통 (MoneyTong)
- 주소: https://moneytong.com
- 한 줄 소개(30자 내외): 세금·연말정산·건강보험·연금·주택금융 정보와 무료 계산기
- 짧은 소개(80자 내외): 공식 자료를 기준으로 세금·4대보험·연금·정부지원금·주택금융을 정리하고, 무료 생활금융 계산기 11개와 2027년 세금 달력을 제공합니다.
- 긴 소개(200자 내외): 머니통은 국세청·법령·공공기관 자료를 확인해 세금, 연말정산, 건강보험, 국민연금, 기초연금, 주택청약, 재산세 같은 생활금융 정보를 한국어로 정리하는 사이트입니다. 연봉 실수령액·퇴직금·대출·이자·취득세·재산세·자동차세·전기요금·전기차 충전비·해외결제(DCC) 계산기 11개를 무료로 제공하며, 2027년 세금·금융 달력으로 신고·납부 일정을 한눈에 볼 수 있습니다. 회원가입 없이 이용하고, 모든 계산은 브라우저에서만 이뤄집니다.
- 카테고리: 금융 / 세금 / 정부지원 / 계산기 (디렉터리가 요구하는 분류에 맞춰 선택)
- 언어·지역: 한국어, 대한민국
- RSS: https://moneytong.com/rss.xml
- llms.txt: https://moneytong.com/llms.txt
- 사이트맵: https://moneytong.com/sitemap.xml
- 로고: https://moneytong.com/images/moneytong-logo-512.png
- 운영: 유니블솔루션 / support@moneytong.com
- 소유 확인용 이메일: support@moneytong.com (네이버·다음 소유 확인에 이메일 주소를 쓰는 경우)

## 5. 진행 체크리스트

- [ ] 배포 후 https://moneytong.com/llms.txt, /llms-full.txt, /calendar/2027, /subscribe, /widgets 가 200으로 열리는지 확인
- [ ] Google Search Console: sitemap.xml 다시 제출, 새 URL 3개 URL 검사 → 색인 요청
- [ ] 네이버 서치어드바이저: 사이트 소유 확인 → 사이트맵 제출 → RSS 제출
- [ ] 다음 검색등록: 사이트 등록 + RSS 등록
- [ ] Bing Webmaster Tools: GSC에서 가져오기 → sitemap 제출
- [ ] llms.txt 디렉터리 2곳에 llms.txt 배포 후 제출
- [ ] (선택) `npm run ping-indexnow`로 신규 글 IndexNow 통보
