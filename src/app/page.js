import Link from "next/link";
import BrowseSection from "./_components/BrowseSection";
import NewsletterForm from "./_components/NewsletterForm";
import HomeSchema from "./_components/HomeSchema";
import { ALL_POSTS, TRENDING, CATEGORIES } from "./_data/site";
import { POST_DATES } from "./_data/series";
import { TOPICS, getTopicPosts } from "./_data/topics";
import { CALCULATORS } from "./_data/calculators";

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

function oneLine(text, max = 96) {
  const clean = (text || "").replace(/\s+/g, " ").trim();
  return clean.length > max ? `${clean.slice(0, max - 1).trimEnd()}…` : clean;
}

export default function HomeV2() {
  return (
    <div className="v2-container">
      <HomeSchema />
      {/* 1. 매스트헤드 — 종이 지면 위 명조 헤드라인과 오른쪽 차례 */}
      <section className="v2-hero">
        <div className="v2-hero-inner">
          <p className="v2-hero-kicker">머니통 · 세금·4대보험·연금·주택금융</p>
          <h1>
            놓치기 쉬운 돈 정보,<br />
            <strong>숫자와 출처로</strong> 확인합니다
          </h1>
          <p className="v2-hero-sub">
            정부지원금·환급금·세금·연금·생활금융 정보를 공식 자료 기준으로 정리합니다.
          </p>
          <div className="v2-hero-actions">
            <Link href="/calculators" className="v2-hero-cta">계산기 바로 보기</Link>
            <Link href="/2027-changes" className="v2-hero-cta v2-hero-cta--ghost">2027년 변경 총정리</Link>
          </div>
        </div>
        <aside className="v2-hero-index" aria-label="머니통 지면 차례">
          <p className="v2-hero-index-title">지면 차례</p>
          <ol className="v2-hero-index-list">
            <li>
              <a href="#home-latest">최신 업데이트</a>
              <span>최근 {LATEST_POSTS.length}편</span>
            </li>
            <li>
              <a href="#home-calcs">많이 찾는 계산기</a>
              <span>무료 {CALCULATORS.length}개</span>
            </li>
            <li>
              <a href="#home-topics">주제별로 보기</a>
              <span>{TOPICS.length}개 주제</span>
            </li>
            <li>
              <a href="#explore">전체 콘텐츠</a>
              <span>글 {ALL_POSTS.length}편 · {CATEGORIES.length}개 분류</span>
            </li>
          </ol>
        </aside>
      </section>

      {/* 2. 주요 글 바로가기 */}
      <section className="v2-trending">
        <div className="v2-trending-inner">
          <span className="v2-trending-label">주요 글</span>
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
              <div key={topic.slug} className="v2-topic-card">
                <h3>
                  <Link href={`/blog/topic/${topic.slug}`}>{topic.label}</Link>
                </h3>
                <p>{topic.blurb}</p>
                <ul>
                  {getTopicPosts(topic).slice(0, 3).map((p) => (
                    <li key={p.slug}>
                      <Link href={`/blog/${p.slug}`}>{p.title}</Link>
                    </li>
                  ))}
                </ul>
                <Link href={`/blog/topic/${topic.slug}`} className="v2-topic-more">
                  {topic.label} 글 전체 보기
                </Link>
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
