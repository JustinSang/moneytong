import Link from 'next/link';
import { SERIES, getSeriesPosts } from '../_data/series';
import MetaText from './MetaText';

// 시리즈 허브 공용 렌더러. 기존 블로그 카드·히어로·목차 스타일을 그대로 재사용한다.
export default function SeriesHub({ seriesId }) {
  const series = SERIES[seriesId];
  if (!series) return null;

  const posts = getSeriesPosts(seriesId);
  const postBySlug = new Map(posts.map((post) => [post.slug, post]));
  const other = Object.values(SERIES).find((item) => item.id !== seriesId);

  const collectionSchema = {
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    name: series.title,
    description: series.description,
    url: `https://moneytong.com${series.href}`,
    dateModified: `${series.updated}T00:00:00.000Z`,
    inLanguage: 'ko-KR',
    mainEntity: {
      '@type': 'ItemList',
      numberOfItems: posts.length,
      itemListElement: posts.map((post, index) => ({
        '@type': 'ListItem',
        position: index + 1,
        url: `https://moneytong.com${post.href}`,
        name: post.title,
      })),
    },
  };

  const breadcrumbSchema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: 'https://moneytong.com' },
      { '@type': 'ListItem', position: 2, name: '시리즈', item: `https://moneytong.com${series.href}` },
      { '@type': 'ListItem', position: 3, name: series.title },
    ],
  };

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(collectionSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <article className="post post--guide series-hub">
        <h1>{series.title}</h1>
        <div className="post-meta-row">
          <span className="post-meta"><MetaText text={`기준일 ${series.updated} · 머니통`} /></span>
          <span className="reading-time">시리즈 허브</span>
          <span className="last-updated">글 {posts.length}개</span>
        </div>

        <div className="hero-card">
          <span className="tag"><MetaText text={`${series.badge} · ${series.subtitle}`} /></span>
          <p className="big" dangerouslySetInnerHTML={{ __html: series.heroBig }} />
          <p className="sub">{series.heroSub}</p>
        </div>

        <p className="series-hub-intro">{series.description}</p>

        <nav className="toc-nav" aria-label="시리즈 목차">
          <strong className="toc-title">이 시리즈의 글</strong>
          <ol className="toc-list">
            {series.groups.map((group) => (
              <li key={group.id}>
                <a href={`#series-${group.id}`}>{group.title} ({group.slugs.length}편)</a>
              </li>
            ))}
          </ol>
        </nav>

        <section className="series-highlights">
          <h2>먼저 챙길 날짜</h2>
          <div className="rel-cards">
            {series.highlights.map((item) => (
              <Link key={`${item.date}-${item.label}`} href={item.href} className="rel-card series-highlight">
                <span className="series-highlight-date">{item.date}</span>
                <strong className="rel-card-title">{item.label}</strong>
                <span className="rel-card-why">해당 글에서 자세히 보기</span>
              </Link>
            ))}
          </div>
        </section>

        {series.groups.map((group) => {
          const groupPosts = group.slugs.map((slug) => postBySlug.get(slug)).filter(Boolean);
          return (
            <section key={group.id} id={`series-${group.id}`} className="series-group">
              <h2>{group.title}</h2>
              <p className="series-group-desc">{group.description}</p>
              <div className="blog-post-grid">
                {groupPosts.map((post) => (
                  <Link key={post.slug} href={post.href} className="blog-post-card series-card">
                    <div className="series-card-top">
                      <span className="series-card-date">{post.date}</span>
                      {(post.labels || []).map((label) => (
                        <span key={label} className="series-card-label">{label}</span>
                      ))}
                    </div>
                    <h3>{post.title}</h3>
                    <p className="blog-post-card-desc">{post.desc}</p>
                    {post.check && post.check.length > 0 && (
                      <ul className="series-check">
                        {post.check.map((item) => <li key={item}>{item}</li>)}
                      </ul>
                    )}
                    <div className="blog-post-card-meta">
                      <span>{post.calc ? '계산기' : '가이드'}</span>
                      <span>읽어보기</span>
                    </div>
                  </Link>
                ))}
              </div>
            </section>
          );
        })}

        {other && (
          <Link className="series-hub-banner" href={other.href}>
            <span className="series-hub-banner-kicker">다른 시리즈</span>
            <strong className="series-hub-banner-title">{other.title}</strong>
            <span className="series-hub-banner-sub">{other.subtitle}</span>
            <span className="series-hub-banner-more">허브 보기</span>
          </Link>
        )}
        <Link className="series-hub-banner" href="/calendar/2027">
          <span className="series-hub-banner-kicker">한 해 일정 한눈에</span>
          <strong className="series-hub-banner-title">🗓️ 2027년 세금·신고·금융 달력</strong>
          <span className="series-hub-banner-sub">1월부터 12월까지 마감일과 제도 시행일을 월별로 정리했습니다.</span>
          <span className="series-hub-banner-more">달력 보기 →</span>
        </Link>
      </article>
    </>
  );
}
