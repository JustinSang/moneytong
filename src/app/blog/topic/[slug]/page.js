import Link from 'next/link';
import { notFound } from 'next/navigation';
import Breadcrumb, { breadcrumbSchema } from '../../../_components/Breadcrumb';
import Icon from '../../../_components/Icon';
import MetaText from '../../../_components/MetaText';
import {
  TOPICS,
  getTopic,
  getTopicPosts,
  getTopicStarters,
  getTopicCalculators,
  getTopicUpdated,
} from '../../../_data/topics';
import { POST_DATES, SERIES, getSeriesPosts } from '../../../_data/series';

export const dynamicParams = false;

export function generateStaticParams() {
  return TOPICS.map((topic) => ({ slug: topic.slug }));
}

export async function generateMetadata({ params }) {
  const { slug } = await params;
  const topic = getTopic(slug);
  if (!topic) return {};
  return {
    title: topic.seoTitle,
    description: topic.seoDescription,
    alternates: { canonical: `/blog/topic/${topic.slug}` },
    openGraph: {
      title: topic.seoTitle,
      description: topic.seoDescription,
      url: `https://moneytong.com/blog/topic/${topic.slug}`,
      type: 'website',
      siteName: '머니통',
      locale: 'ko_KR',
    },
  };
}

function oneLine(text, max = 96) {
  const clean = (text || '').replace(/\s+/g, ' ').trim();
  return clean.length > max ? `${clean.slice(0, max - 1).trimEnd()}…` : clean;
}

function postDate(slug) {
  return POST_DATES[slug] || '';
}

export default async function TopicHubPage({ params }) {
  const { slug } = await params;
  const topic = getTopic(slug);
  if (!topic) notFound();

  const posts = getTopicPosts(topic);
  const starters = getTopicStarters(topic);
  const calculators = getTopicCalculators(topic);
  const updated = getTopicUpdated(topic);
  const latest = posts.slice(0, 5);
  const otherTopics = TOPICS.filter((item) => item.slug !== topic.slug);
  const series = topic.series ? SERIES[topic.series] : null;
  const starterSlugs = new Set(starters.map((p) => p.slug));
  const topicSlugs = new Set(posts.map((p) => p.slug));
  const seriesPicks = series
    ? getSeriesPosts(series.id)
        .filter((p) => topicSlugs.has(p.slug) && !starterSlugs.has(p.slug) && !p.calc)
        .slice(0, 3)
    : [];

  const breadcrumbItems = [
    { name: '홈', href: '/' },
    { name: '주제별 글', href: '/blog' },
    { name: topic.label },
  ];

  const collectionSchema = {
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    name: topic.seoTitle,
    description: topic.seoDescription,
    url: `https://moneytong.com/blog/topic/${topic.slug}`,
    dateModified: `${updated}T00:00:00.000Z`,
    inLanguage: 'ko-KR',
    mainEntity: {
      '@type': 'ItemList',
      numberOfItems: posts.length,
      itemListElement: posts.map((p, index) => ({
        '@type': 'ListItem',
        position: index + 1,
        url: `https://moneytong.com/blog/${p.slug}`,
        name: p.title,
      })),
    },
  };

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(collectionSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema(breadcrumbItems)) }} />
      <article className="post post--guide topic-hub">
        <Breadcrumb items={breadcrumbItems} className="breadcrumb--inline" />
        <h1>{topic.label} 주제 글 모음</h1>
        <div className="post-meta-row">
          <span className="post-meta"><MetaText text={`기준일 ${updated} · 머니통`} /></span>
          <span className="reading-time">글 {posts.length}편</span>
          <span className="last-updated">계산기 {calculators.length}개</span>
        </div>
        <div className="hero-card">
          <span className="tag">주제별 글</span>
          <p className="big">{topic.label}<br /><em>글을 한곳에</em></p>
          <p className="sub">{topic.blurb}</p>
        </div>
        <p className="series-hub-intro">{topic.intro}</p>

        <section className="series-group" aria-labelledby="topic-starters">
          <h2 id="topic-starters">입문 {starters.length}편</h2>
          <p className="series-group-desc">이 주제를 처음 볼 때 먼저 읽으면 좋은 글입니다.</p>
          <div className="rel-cards topic-starter-cards">
            {starters.map((p, index) => (
              <Link key={p.slug} href={`/blog/${p.slug}`} className="rel-card">
                <span className="series-card-label">입문 {index + 1}</span>
                <strong className="rel-card-title">{p.title}</strong>
                <span className="rel-card-why">{oneLine(p.desc, 80)}</span>
              </Link>
            ))}
          </div>
        </section>

        <section className="series-group" aria-labelledby="topic-calculators">
          <h2 id="topic-calculators">계산기</h2>
          <p className="series-group-desc">이 주제의 글과 함께 쓰면 좋은 계산기입니다. 카드를 누르면 계산기와 계산 기준으로 이동합니다.</p>
          <div className="blog-post-grid calculator-grid">
            {calculators.map((item) => (
              <Link key={item.slug} href={`/blog/${item.slug}`} className="blog-post-card calculator-card">
                <div className="calculator-card-top">
                  <span className="calculator-card-icon"><Icon name={item.icon} /></span>
                  <span className="series-card-label">{item.tag}</span>
                </div>
                <h3>{item.name}</h3>
                <p className="blog-post-card-desc">{item.desc}</p>
              </Link>
            ))}
          </div>
        </section>

        <section className="series-group" aria-labelledby="topic-latest">
          <h2 id="topic-latest">최신 업데이트</h2>
          <p className="series-group-desc">기준일이 최신인 글부터 모았습니다.</p>
          <ul className="v2-latest-list">
            {latest.map((p) => (
              <li key={p.slug} className="v2-latest-item">
                <Link href={`/blog/${p.slug}`} className="v2-latest-link">
                  <span className="v2-latest-title">{p.title}</span>
                </Link>
                <time className="v2-latest-date" dateTime={postDate(p.slug)}>
                  기준일 {postDate(p.slug)}
                </time>
              </li>
            ))}
          </ul>
        </section>

        {series && (
          <section className="series-group" aria-labelledby="topic-series">
            <h2 id="topic-series">시리즈로 이어 읽기</h2>
            <p className="series-group-desc">이 주제와 이어지는 시리즈 글을 골랐습니다.</p>
            <Link className="series-hub-banner topic-series-banner" href={series.href}>
              <span className="series-hub-banner-kicker">{series.badge}</span>
              <strong className="series-hub-banner-title">{series.title}</strong>
              <span className="series-hub-banner-sub">{series.subtitle}</span>
              <span className="series-hub-banner-more">시리즈 전체 글 보기</span>
            </Link>
            {seriesPicks.length > 0 && (
              <div className="rel-cards topic-series-cards">
                {seriesPicks.map((p) => (
                  <Link key={p.slug} href={p.href} className="rel-card">
                    <span className="series-card-label">이어 읽기</span>
                    <strong className="rel-card-title">{p.title}</strong>
                    <span className="rel-card-why">{oneLine(p.desc, 80)}</span>
                  </Link>
                ))}
              </div>
            )}
          </section>
        )}

        <section className="series-group" aria-labelledby="topic-all">
          <h2 id="topic-all">전체 글 {posts.length}편</h2>
          <p className="series-group-desc">제목과 한 줄 요약, 기준일을 함께 적었습니다.</p>
          <ul className="v2-latest-list">
            {posts.map((p) => (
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
        </section>

        <section className="series-group" aria-labelledby="topic-others">
          <h2 id="topic-others">다른 주제 글 보기</h2>
          <div className="rel-cards topic-other-cards">
            {otherTopics.map((item) => (
              <Link key={item.slug} href={`/blog/topic/${item.slug}`} className="rel-card">
                <strong className="rel-card-title">{item.label}</strong>
                <span className="rel-card-why">{item.blurb}</span>
              </Link>
            ))}
          </div>
        </section>
      </article>
    </>
  );
}
