import Link from 'next/link';
import { getCalculator, getCalculatorsForPost } from '../_data/calculators';
import { ALL_POSTS } from '../_data/site';

const POST_BY_SLUG = new Map(ALL_POSTS.map((p) => [p.slug, p]));

// 계산기 페이지 상단 카드 — 계산기와 설명을 양방향으로 연결한다.
// 설명 글이 따로 있으면 함께 보여 주고, 없으면 이 페이지의 설명 섹션(#section-0)으로 보낸다.
// 광고가 아니라 안내 카드이며, 계산기 위젯 바깥(위)에 둔다.
export function CalculatorGuideCard({ slug }) {
  const calc = getCalculator(slug);
  if (!calc) return null;
  const guide = calc.guide ? POST_BY_SLUG.get(calc.guide) : null;
  return (
    <aside className="calc-guide-card" aria-label="이 계산기 설명 글">
      <div className="calc-guide-text">
        <strong>이 계산기 설명 글</strong>
        <p>
          계산 기준과 한계는 이 페이지 아래 설명에서 확인할 수 있습니다.
          {guide ? ' 관련 제도는 함께 보는 글에서 이어서 확인하세요.' : ''}
        </p>
      </div>
      <div className="calc-guide-actions">
        <a className="calc-guide-link" href="#section-0">계산 기준과 예시 보기</a>
        {guide && (
          <Link className="calc-guide-link calc-guide-link--ghost" href={`/blog/${guide.slug}`}>
            함께 보는 글: {guide.title}
          </Link>
        )}
      </div>
    </aside>
  );
}

// 글 상단 '직접 계산하기' 버튼. 계산기 데이터의 posts 매핑을 역방향으로 읽는다.
// 링크 대상은 모두 실제 계산기 글(/blog/{slug})이라 새 라우트가 필요 없다.
export function PostCalculatorActions({ slug }) {
  const calcs = getCalculatorsForPost(slug).slice(0, 2);
  if (!calcs.length) return null;
  return (
    <div className="calc-action-row" aria-label="직접 계산하기">
      <span className="calc-action-label">직접 계산하기</span>
      {calcs.map((calc) => (
        <Link key={calc.slug} className="calc-action-link" href={`/blog/${calc.slug}`}>
          {calc.name}
        </Link>
      ))}
    </div>
  );
}

// 글 본문 아래 보조 링크 줄. 상단 '직접 계산하기'와 달리 연결된 계산기를 모두 보여 주고,
// 관련 글 목록과 구분되도록 calc-action-row에 하단 변형만 더한다.
export function PostCalculatorLinks({ slug }) {
  const calcs = getCalculatorsForPost(slug);
  if (!calcs.length) return null;
  return (
    <div className="calc-action-row calc-action-row--bottom" aria-label="이 글과 함께 쓰는 계산기">
      <span className="calc-action-label">이 글과 함께 쓰는 계산기</span>
      {calcs.map((calc) => (
        <Link key={calc.slug} className="calc-action-link" href={`/blog/${calc.slug}`}>
          {calc.name}
        </Link>
      ))}
    </div>
  );
}
