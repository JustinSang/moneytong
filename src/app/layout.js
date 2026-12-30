import "./globals.css";
import Link from "next/link";
import Script from "next/script";
import localFont from "next/font/local";
import SiteNav from "./_components/SiteNav";
import { TOPICS } from "./_data/topics";

// 본문용 한글 웹폰트(Pretendard 가변, OFL) — 시스템 폰트 낙차를 없애고 자간·굵기를 일정하게 유지한다.
// KS X 1001 한글 2,350자 + KS 기호 + 빌드 산출물 등장 문자로 서브셋해 528KB(원본 2.06MB).
// 다시 만들 때는 `npm run build` 후 `python3 scripts/subset_pretendard.py`(fontTools·brotli 필요).
const pretendard = localFont({
  src: "./fonts/PretendardVariable.woff2",
  weight: "45 920",
  display: "swap",
  variable: "--font-pretendard",
  fallback: ["Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", "sans-serif"],
  adjustFontFallback: false,
});

// 헤드라인용 명조(나눔명조 Bold, OFL) — 신문 지면의 제목 활자를 본문 고딕(Pretendard)과 짝짓는다.
// 한글 상용 2,350자(KS X 1001) + 라틴/문장부호로 서브셋해 392KB. 자세한 라이선스는 NOTICE.
const nanumSerif = localFont({
  src: "./fonts/NanumMyeongjo-Bold.woff2",
  weight: "700",
  style: "normal",
  display: "swap",
  variable: "--font-nanum-serif",
  fallback: ["Nanum Myeongjo", "Noto Serif KR", "AppleMyungjo", "Batang", "serif"],
  adjustFontFallback: false,
});
export const metadata = {
  metadataBase: new URL("https://moneytong.com"),
  title: {
    default: "머니통 (MoneyTong) - 일상 속 돈 정보 통하기",
    template: "%s | 머니통",
  },
  description: "세금, 4대보험, 연금, 주택금융, 정부지원금을 공식 자료로 정리하고 무료 생활금융 계산기를 제공하는 머니통입니다.",
  icons: { icon: "/favicon.svg" },
  alternates: {
    canonical: "./",
    types: {
      "application/rss+xml": [{ url: "/rss.xml", title: "머니통" }],
    },
  },
  other: { "google-adsense-account": "ca-pub-6015296958669413" },
};

export default function RootLayout({ children }) {
  return (
    <html lang="ko" suppressHydrationWarning className={`${pretendard.variable} ${nanumSerif.variable}`}>
      <body>
        <Script id="mt-theme-init" strategy="beforeInteractive">
          {"(function(){try{var t=localStorage.getItem('mt-theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t);var s=localStorage.getItem('mt-read-size');if(s==='sm'||s==='lg')document.documentElement.setAttribute('data-read-size',s);}catch(e){}})();"}
        </Script>
        {/* 애드센스 광고 로더 — NEXT_PUBLIC_ADSENSE_ENABLED가 'true'일 때만 렌더한다.
            재심사 중에는 로더도 내보내지 않아 광고 요청이 0건이 되게 한다. 사이트 소유 확인은
            metadata.other의 google-adsense-account 메타 태그와 ads.txt로 유지한다. */}
        {process.env.NEXT_PUBLIC_ADSENSE_ENABLED === "true" ? (
          <script
            async
            src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6015296958669413"
            crossOrigin="anonymous"
          />
        ) : null}
        {/* GA4 — NEXT_PUBLIC_GA_ID 설정(예: G-XXXXXXXXXX) 시에만 렌더. 애드센스와 동일 raw script 패턴. */}
        {process.env.NEXT_PUBLIC_GA_ID ? (
          <>
            <script async src={`https://www.googletagmanager.com/gtag/js?id=${process.env.NEXT_PUBLIC_GA_ID}`} />
            <script
              dangerouslySetInnerHTML={{
                __html: `window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','${process.env.NEXT_PUBLIC_GA_ID}');`,
              }}
            />
          </>
        ) : null}
        <SiteNav />
        <main className="content">
          {children}
        </main>
        <footer className="site-footer">
          <div className="footer-inner">
            <div className="footer-brand">
              <Link href="/" className="footer-logo" aria-label="머니통 홈">
                MONEY<small>TONG</small>
              </Link>
              <p className="disclaimer-text">
                본 사이트의 모든 금융 정보는 참고용이며, 법적 책임의 근거로 사용될 수 없습니다. 실제 거래 시 금융기관의 최신 정보를 확인하시기 바랍니다.
              </p>
            </div>
            <nav className="footer-col" aria-label="사이트 안내">
              <span className="footer-col-title">안내</span>
              <div className="footer-links">
                <Link href="/calculators">계산기 모음</Link>
                <Link href="/about">소개</Link>
                <Link href="/authors">편집팀</Link>
                <Link href="/editorial-policy">편집 원칙</Link>
                <Link href="/how-we-make-money">수익 구조</Link>
                <Link href="/corrections">정정 안내</Link>
                <Link href="/privacy">개인정보처리방침</Link>
                <Link href="/terms">이용약관</Link>
                <Link href="/contact">문의하기</Link>
                <a href="/rss.xml" className="footer-rss-link" aria-label="RSS 피드 구독">RSS 구독</a>
              </div>
            </nav>
            <nav className="footer-col footer-col-topics" aria-label="주제별 글 모음">
              <span className="footer-col-title">주제별 글</span>
              <div className="footer-topics">
                {TOPICS.map((topic) => (
                  <Link key={topic.slug} href={`/blog/topic/${topic.slug}`}>
                    {topic.label}
                  </Link>
                ))}
              </div>
            </nav>
          </div>
          <p className="footer-legal">© 머니통 · 운영 유니블솔루션 · 공식 자료를 기준으로 정리하고, 오류는 정정 안내에 따라 고칩니다.</p>
        </footer>
      </body>
    </html>
  );
}
