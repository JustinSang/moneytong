import Link from 'next/link';
import { notFound } from 'next/navigation';
import { AUTHOR_LIST, authorPath, getAuthor, personSchema } from '../../_data/authors';

export const dynamicParams = false;

export function generateStaticParams() {
  return AUTHOR_LIST.map((profile) => ({ slug: profile.slug }));
}

export async function generateMetadata({ params }) {
  const { slug } = await params;
  const profile = getAuthor(slug);
  if (!profile) return {};
  const title = `${profile.name}: ${profile.role} 명의 소개 | 머니통`;
  const description = `${profile.name}은 머니통의 ${profile.role} 명의입니다. ${profile.summary} 하는 일과 연락처, 편집 원칙 링크를 안내합니다.`;
  return {
    title: { absolute: title },
    description,
    alternates: { canonical: authorPath(profile) },
    openGraph: {
      title: `${profile.name}: ${profile.role} 명의 소개`,
      description,
      url: `https://moneytong.com${authorPath(profile)}`,
      type: 'website',
      siteName: '머니통',
      locale: 'ko_KR',
    },
  };
}

export default async function AuthorProfilePage({ params }) {
  const { slug } = await params;
  const profile = getAuthor(slug);
  if (!profile) notFound();

  const breadcrumbSchema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: '홈', item: 'https://moneytong.com' },
      { '@type': 'ListItem', position: 2, name: '편집팀 소개', item: 'https://moneytong.com/authors' },
      {
        '@type': 'ListItem',
        position: 3,
        name: profile.name,
        item: `https://moneytong.com${authorPath(profile)}`,
      },
    ],
  };

  return (
    <div className="post trust-page">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumbSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(personSchema(profile)) }} />
      <h1>{profile.name}</h1>
      <p className="post-meta">
        최종 수정일: 2026-12-31 · 역할: {profile.role}
      </p>
      <p>{profile.description}</p>

      <h3>하는 일</h3>
      <ul>
        {profile.duties.map((duty, i) => (
          <li key={i}>{duty}</li>
        ))}
      </ul>

      <h3>이 명의가 표시되는 곳</h3>
      <p>{profile.where}</p>
      <p>
        작성과 검수의 기준은 <a href="/editorial-policy">편집 원칙</a>에 정리했습니다. 머니통의 작성·검수 명의는{' '}
        <Link href="/authors">편집팀 소개</Link>에서 한 번에 볼 수 있습니다.
      </p>

      <h3>연락처</h3>
      <p>
        오류 신고와 정정 요청은 <a href="mailto:support@moneytong.com">support@moneytong.com</a>으로 보내 주세요.
        처리 절차는 <a href="/corrections">정정 안내</a>, 일반 문의는 <a href="/contact">문의 페이지</a>에서 확인할
        수 있습니다.
      </p>

      <h3>함께 보는 문서</h3>
      <p>
        <Link href="/authors">편집팀 소개</Link> · <a href="/editorial-policy">편집 원칙</a> ·{' '}
        <a href="/how-we-make-money">수익 구조 안내</a> · <a href="/about">머니통 소개</a>
      </p>
    </div>
  );
}
