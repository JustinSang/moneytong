import { notFound } from 'next/navigation';
import { CALCULATORS } from '../../_data/calculators';
import EmbedCalculator from './EmbedCalculator';
import EmbedResize from './EmbedResize';

// 계산기 컴포넌트가 있는 슬러그만 정적 생성한다. 계산기 글이 아닌 슬러그는 라우트에 없다.
export const dynamicParams = false;

export function generateStaticParams() {
  return CALCULATORS.map((item) => ({ slug: item.slug }));
}

function findCalculator(slug) {
  return CALCULATORS.find((item) => item.slug === slug);
}

export async function generateMetadata({ params }) {
  const { slug } = await params;
  const item = findCalculator(slug);
  if (!item) {
    return { robots: { index: false, follow: true } };
  }
  return {
    title: item.name,
    description: item.desc,
    robots: { index: false, follow: true },
    alternates: { canonical: `https://moneytong.com/blog/${slug}` },
  };
}

export default async function EmbedPage({ params }) {
  const { slug } = await params;
  const item = findCalculator(slug);
  if (!item) notFound();

  return (
    <div className="embed-root" data-embed-slug={slug}>
      <h1 className="embed-sr-only">{item.name}</h1>
      <EmbedCalculator slug={slug} />
      <div className="embed-footer">
        <a
          className="embed-origin"
          href={`https://moneytong.com/blog/${slug}`}
          target="_blank"
          rel="noopener noreferrer"
        >
          원본 계산기: 머니통
        </a>
        <p className="embed-disclaimer">계산 결과는 참고용이며 실제 세액·조건과 다를 수 있습니다.</p>
        <p className="embed-privacy">입력값은 브라우저에서만 계산되며 서버로 보내지 않습니다.</p>
      </div>
      <EmbedResize />
    </div>
  );
}
