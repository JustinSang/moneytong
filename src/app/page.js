import Link from "next/link";
import BrowseSection from "./_components/BrowseSection";
import NewsletterForm from "./_components/NewsletterForm";
import HomeSchema from "./_components/HomeSchema";
import { ALL_POSTS, TRENDING } from "./_data/site";
import { POST_DATES } from "./_data/series";

const POST_BY_SLUG = new Map(ALL_POSTS.map((p) => [p.slug, p]));

function postDate(slug) {
  return POST_DATES[slug] || "";
}

function byNewest(a, b) {
  const byDate = postDate(b.slug).localeCompare(postDate(a.slug));
  return byDate !== 0 ? byDate : a.slug.localeCompare(b.slug);
}

// 최신 업데이트: site.js의 전체 글(ALL_POSTS)을 기준일 최신순으로 자동 정렬한다.
const LATEST_POSTS = [...ALL_POSTS].filter((p) => postDate(p.slug)).sort(byNewest).slice(0, 7);

const FEATURED_CALCULATORS = [
  { slug: "salary-calculator", label: "연봉 실수령액" },
  { slug: "interest-calculator", label: "예금 이자" },
  { slug: "loan-calculator", label: "대출 상환액" },
  { slug: "acquisition-tax-calculator", label: "취득세" },
];

const TOPICS = [
  {
    id: "tax",
    label: "세금",
    blurb: "연말정산, 종합소득세, 부가가치세, 재산세·취득세 신고 일정과 계산",
    tags: ["tax", "property-tax", "acquisition-tax"],
  },
  {
    id: "insurance",
    label: "4대보험",
    blurb: "건강보험료, 장기요양보험, 국민연금, 고용보험 기준과 환급",
    tags: ["health-insurance"],
  },
  {
    id: "pension",
    label: "연금",
    blurb: "국민연금, 기초연금, 퇴직연금·IRP·연금저축",
    tags: ["pension"],
  },
  {
    id: "housing",
    label: "주택금융",
    blurb: "청약, 전세대출, 주택연금, 주택 관련 세금",
    tags: ["housing", "jeonse", "loan", "subscription"],
  },
  {
    id: "welfare",
    label: "정부지원금",
    blurb: "근로장려금, 장학금, 실업급여 등 신청 조건과 일정",
    tags: ["welfare"],
  },
];

function oneLine(text, max = 96) {
  const clean = (text || "").replace(/\s+/g, " ").trim();
  return clean.length > max ? `${clean.slice(0, max - 1).trimEnd()}…` : clean;
}

function latestByTags(tags, limit = 3) {
  return ALL_POSTS.filter((p) => (p.tags || []).some((t) => tags.includes(t)))
    .sort(byNewest)
    .slice(0, limit);
}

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

      {/* 3. 최신 업데이트 — 첫 화면에서 바로 진입 */}
      <section className="v2-latest" aria-labelledby="home-latest">
        <div className="v2-latest-inner">
          <div className="v2-section-head">
            <h2 id="home-latest">최신 업데이트</h2>
            <Link href="/blog" className="v2-home-link">전체 글 보기</Link>
          </div>
          <ul className="v2-latest-list">
            {LATEST_POSTS.map((p) => (
              <li key={p.slug} className="v2-latest-item">
                <Link href={`/blog/${p.slug}`} className="v2-latest-link">
                  <span className="v2-latest-title">{p.title}</span>
                  <span className="v2-latest-desc">{oneLine(p.desc, 96)}</span>
                </Link>
                <time className="v2-latest-date" dateTime={postDate(p.slug)}>
                  기준일 {postDate(p.slug)}
                </time>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* 4. 많이 찾는 계산기 */}
      <section className="v2-calcs" aria-labelledby="home-calcs">
        <div className="v2-calcs-inner">
          <div className="v2-section-head">
            <h2 id="home-calcs">많이 찾는 계산기</h2>
            <Link href="/calculators" className="v2-home-link">계산기 전체 보기</Link>
          </div>
          <div className="v2-calc-grid">
            {FEATURED_CALCULATORS.map((c) => {
              const post = POST_BY_SLUG.get(c.slug);
              if (!post) return null;
              return (
                <Link key={c.slug} href={`/blog/${c.slug}`} className="v2-calc-card">
                  <strong>{c.label}</strong>
                  <span>{oneLine(post.desc, 72)}</span>
                </Link>
              );
            })}
          </div>
        </div>
      </section>

      {/* 5. 주제별 진입 카드 */}
      <section className="v2-topics" aria-labelledby="home-topics">
        <div className="v2-topics-inner">
          <div className="v2-section-head">
            <h2 id="home-topics">주제별로 보기</h2>
            <Link href="/blog" className="v2-home-link">블로그 전체</Link>
          </div>
          <div className="v2-topic-grid">
            {TOPICS.map((topic) => (
              <div key={topic.id} className="v2-topic-card">
                <h3>
                  <Link href="/blog">{topic.label}</Link>
                </h3>
                <p>{topic.blurb}</p>
                <ul>
                  {latestByTags(topic.tags).map((p) => (
                    <li key={p.slug}>
                      <Link href={`/blog/${p.slug}`}>{p.title}</Link>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* 6. 카테고리 타일 + 필터 탐색 그리드 */}
      <BrowseSection />

      {/* 7. 업데이트 알림 섹션 */}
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
