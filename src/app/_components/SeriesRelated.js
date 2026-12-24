import Link from 'next/link';
import { ALL_POSTS } from '../_data/site';
import { getRelatedPosts, getSeries } from '../_data/series';
import { CALCULATOR_HUB, isCalculatorSlug } from '../_data/calculators';

// 글 하단 자동 내부링크: 같은 시리즈·태그 기준 관련글 3개 + 시리즈 허브 링크 + 계산기 글이면 계산기 허브 링크.
export default function SeriesRelated({ slug }) {
  const current = ALL_POSTS.find((post) => post.slug === slug);
  if (!current) return null;

  const related = getRelatedPosts(slug, 3);
  const series = current.series ? getSeries(current.series) : null;
  const calculator = isCalculatorSlug(slug);
  if (related.length === 0 && !series && !calculator) return null;

  return (
    <section className="series-related" aria-label="이어서 읽을 글">
      <h2>이 글과 함께 보면</h2>
      <div className="rel-cards">
        {related.map((post) => (
          <Link key={post.slug} href={post.href} className="rel-card">
            <strong className="rel-card-title">{post.title}</strong>
            <span className="rel-card-why">{post.why}</span>
          </Link>
        ))}
        {series && (
          <Link className="series-hub-banner" href={series.href}>
            <span className="series-hub-banner-kicker">{series.emoji} {series.badge} 시리즈</span>
            <strong className="series-hub-banner-title">{series.title}</strong>
            <span className="series-hub-banner-sub">{series.subtitle}</span>
            <span className="series-hub-banner-more">허브에서 전체 글 보기 →</span>
          </Link>
        )}
        {calculator && (
          <Link className="series-hub-banner calculator-hub-banner" href={CALCULATOR_HUB.href}>
            <span className="series-hub-banner-kicker">🧮 다른 계산기</span>
            <strong className="series-hub-banner-title">{CALCULATOR_HUB.title}</strong>
            <span className="series-hub-banner-sub">급여·퇴직금·대출·세금·전기요금 계산기를 허브에서 한 번에 골라보세요.</span>
            <span className="series-hub-banner-more">다른 계산기 보러 가기 →</span>
          </Link>
        )}
      </div>
    </section>
  );
}
