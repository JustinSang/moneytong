import Link from 'next/link';
import { CATEGORIES, ALL_POSTS } from '../_data/site';
import { TOPICS, byNewest } from '../_data/topics';
import { POST_DATES } from '../_data/series';
import Icon from '../_components/Icon';
import s from '../_components/growth.module.css';

const SITE = 'https://moneytong.com';

export const metadata = {
  title: '블로그: 정부지원금·세금·연금 가이드 총정리',
  description: '정부지원금, 세금 계산기, 연금 복지 등 생활 금융 정보를 카테고리별로 모아볼 수 있습니다. 공식 자료를 참고한 가이드와 무료 계산기를 확인하세요.',
  alternates: { canonical: '/blog' },
};

const breadcrumb = {
  '@context': 'https://schema.org',
  '@type': 'BreadcrumbList',
  itemListElement: [
    { '@type': 'ListItem', position: 1, name: '홈', item: SITE },
    { '@type': 'ListItem', position: 2, name: '블로그', item: `${SITE}/blog` },
  ],
};

const collectionPage = {
  '@context': 'https://schema.org',
  '@type': 'CollectionPage',
  '@id': `${SITE}/blog#webpage`,
  url: `${SITE}/blog`,
  name: '머니통 블로그 — 정부지원금·세금·연금 가이드',
  description: '세금·4대보험·연금·주택금융·생활금융 계산기 글을 주제별로 모은 머니통 글 목록.',
  inLanguage: 'ko-KR',
  isPartOf: { '@type': 'WebSite', name: '머니통', url: SITE },
  mainEntity: {
    '@type': 'ItemList',
    numberOfItems: ALL_POSTS.length,
    itemListElement: ALL_POSTS.map((p, i) => ({
      '@type': 'ListItem',
      position: i + 1,
      name: p.title,
      url: `${SITE}/blog/${p.slug}`,
    })),
  },
};

export default function BlogIndexPage() {
  return (
    <div className="blog-index">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumb) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(collectionPage) }} />
      <h1>머니통 블로그</h1>
      <p className="blog-index-desc">
        정부지원금, 세금, 연금, 보험 등 생활 금융의 핵심 정보를 카테고리별로 정리했습니다.<br />
        공식 법령과 공공기관 자료를 참고한 정보입니다. 각 글의 기준일과 출처를 확인해 주세요.
      </p>
      <div className="blog-topic-nav" role="navigation" aria-label="주제별 글">
        <span className="blog-topic-nav-label">주제별로 보기</span>
        <div className="blog-topic-links">
          {TOPICS.map((topic) => (
            <Link key={topic.slug} href={`/blog/topic/${topic.slug}`} className="blog-topic-chip">
              <Icon name={topic.icon} />
              <span>{topic.label}</span>
            </Link>
          ))}
        </div>
      </div>
      <div className={s.related} style={{ marginBottom: '24px' }}>
        <Link className={s.btn} href="/calendar/2027">
          2027년 세금·금융 달력
        </Link>
        <Link className={s.btn} href="/subscribe">
          새 글 받아보기
        </Link>
        <Link className={s.btn} href="/widgets">
          계산기 위젯 붙이기
        </Link>
      </div>
      <p className="blog-sort-note">각 분류 글은 기준일 최신순으로 정렬했습니다.</p>
      {CATEGORIES.map((cat) => {
        const posts = [...cat.posts].sort(byNewest);
        return (
          <section key={cat.id} className="blog-cat-section">
            <div className="blog-cat-header">
              <span className="blog-cat-emoji"><Icon name={cat.icon} /></span>
              <h2>{cat.label}</h2>
            </div>
            <p className="blog-cat-blurb">{cat.blurb}</p>
            <div className="blog-post-grid">
              {posts.map((post) => (
                <Link
                  key={post.slug}
                  href={`/blog/${post.slug}`}
                  className="blog-post-card"
                >
                  <h3>{post.title}</h3>
                  <p className="blog-post-card-desc">{post.desc}</p>
                  <div className="blog-post-card-meta">
                    <time dateTime={POST_DATES[post.slug] || undefined}>
                      {POST_DATES[post.slug] ? `기준일 ${POST_DATES[post.slug]}` : ''}
                    </time>
                    {post.calc && <span className="blog-post-card-badge">계산기</span>}
                  </div>
                </Link>
              ))}
            </div>
          </section>
        );
      })}
    </div>
  );
}
