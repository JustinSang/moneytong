import Link from "next/link";
import BrowseSection from "./_components/BrowseSection";
import NewsletterForm from "./_components/NewsletterForm";
import HomeSchema from "./_components/HomeSchema";
import { TRENDING } from "./_data/site";

export default function HomeV2() {
  return (
    <div className="v2-container">
      <HomeSchema />
      {/* 1. 다크 프리미엄 히어로 */}
      <section className="v2-hero">
        <div className="v2-hero-inner">
          <h1>
            놓치기 쉬운 돈 정보,<br />
            <strong>숫자와 출처로</strong> 확인합니다
          </h1>
          <p className="v2-hero-sub">
            정부지원금·환급금·세금·연금·생활금융 정보를 공식 자료 기준으로 정리합니다.
          </p>
          <div className="v2-hero-actions">
            <Link href="/calculators" className="v2-hero-cta">계산기 바로 보기</Link>
            <Link href="#explore" className="v2-hero-cta v2-hero-cta--ghost">글 목록 보기</Link>
          </div>

          {/* 정보 특성 지표 */}
          <div className="v2-stats-row">
            <div className="v2-stat">
              <span className="v2-stat-number">공식</span>
              <span className="v2-stat-label">공공데이터</span>
            </div>
            <div className="v2-stat-divider"></div>
            <div className="v2-stat">
              <span className="v2-stat-number">FREE</span>
              <span className="v2-stat-label">무료 공개</span>
            </div>
            <div className="v2-stat-divider"></div>
            <div className="v2-stat">
              <span className="v2-stat-number">3분</span>
              <span className="v2-stat-label">핵심 요약</span>
            </div>
          </div>
        </div>
      </section>

      {/* 2. 주요 글 바로가기 */}
      <section className="v2-trending">
        <div className="v2-trending-inner">
          <span className="v2-trending-label">주요 글 둘러보기</span>
          <div className="v2-trending-items">
            {TRENDING.map((t) => (
              <Link key={t.href} href={t.href} className="v2-trending-tag">
                {t.label}
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* 3+4. 카테고리 타일 + 필터 탐색 그리드 */}
      <BrowseSection />

      {/* 5. 업데이트 알림 섹션 */}
      <section className="v2-newsletter">
        <div className="v2-newsletter-inner">
          <h3>업데이트 알림</h3>
          <p>새 체크리스트와 세금·금융 가이드를 PDF와 RSS로 바로 확인할 수 있습니다.</p>
          <NewsletterForm />
        </div>
      </section>
    </div>
  );
}
