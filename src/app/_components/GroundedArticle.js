// 그라운딩 글 재사용 템플릿 — 구조화된 article model을 받아 moneytong 비주얼 카드로 렌더.
// 사실 비주얼(self-check/steps/timeline/bars/table)의 데이터는 반드시 grounded_facts에서 옴.
// 데이터 없는 비주얼은 이 컴포넌트가 렌더하지 않음(사실 없으면 생략 = 그라운딩 원칙의 비주얼 확장).
// 확정 포맷(2026-08-07): A뼈대(요약/자가진단/바/스텝) + B킬러요소(계산기·변경점요약·부정수급경고·관련글카드).
import Calculator from './Calculator';
import AcqTaxCalculator from './AcqTaxCalculator';
import PropTaxCalculator from './PropTaxCalculator';
import CarTaxCalculator from './CarTaxCalculator';
import LoanCalculator from './LoanCalculator';
import InterestCalculator from './InterestCalculator';
import SeveranceCalculator from './SeveranceCalculator';
import SalaryCalculator from './SalaryCalculator';
import ElectricityCalculator from './ElectricityCalculator';
import ContractPowerCalculator from './ContractPowerCalculator';
import EvChargingCalculator from './EvChargingCalculator';
import DccCalculator from './DccCalculator';
import PodcastPlayer from './PodcastPlayer';
import SeriesRelated from './SeriesRelated';
import EmbedCodeBox from './EmbedCodeBox';
import { stripEmoji } from './Icon';
import MetaText from './MetaText';
import AdSlot from './AdSlot';
import ReadingProgress from './ReadingProgress';
import ShareBar from './ShareBar';
import ReadingTools from './ReadingTools';
import Toc from './Toc';
import { PostContinue, SubscribeCta } from './PostEnd';
import Breadcrumb, { breadcrumbSchema as buildBreadcrumbSchema } from './Breadcrumb';
import { CalculatorGuideCard, PostCalculatorActions, PostCalculatorLinks } from './CalcLinks';
import { getPrimaryTopic } from '../_data/topics';
import {
  ARTICLE_AUTHOR,
  ARTICLE_REVIEWER,
  authorPath,
  getReviewDate,
  personRef,
} from '../_data/authors';
import { Fragment } from 'react';

// 고정된 글 데이터의 안전한 링크만 변환한다. 다른 HTML은 실행하지 않는다.
function LinkedText({ text }) {
  if (typeof text !== 'string') return text;
  const pattern = /<a\s+href=(["'])(https?:\/\/[^"']+|\/(?!\/)[^"']*)\1[^>]*>([\s\S]*?)<\/a>/gi;
  const result = [];
  let lastIndex = 0;
  for (const match of text.matchAll(pattern)) {
    result.push(text.slice(lastIndex, match.index));
    const href = match[2];
    const label = match[3].replace(/<[^>]*>/g, '');
    const external = /^https?:\/\//i.test(href);
    result.push(<a key={match.index} href={href} {...(external ? { target: '_blank', rel: 'noopener noreferrer' } : {})}>{label}</a>);
    lastIndex = match.index + match[0].length;
  }
  result.push(text.slice(lastIndex));
  return result;
}

function Visual({ visual }) {
  if (!visual || !visual.type) return null;
  switch (visual.type) {
    case 'self-check':
      if (!visual.items || visual.items.length === 0) return null;
      return (
        <div className="self-check">
          {visual.heading && <h3>{visual.heading}</h3>}
          {visual.lead && <p className="lead">{visual.lead}</p>}
          <ul>{visual.items.map((it, i) => <li key={i} dangerouslySetInnerHTML={{ __html: it }} />)}</ul>
          {visual.verdict && <p className="verdict"><LinkedText text={visual.verdict} /></p>}
        </div>
      );
    case 'steps':
      if (!visual.steps || visual.steps.length === 0) return null;
      return <ol className="steps">{visual.steps.map((s, i) => <li key={i} dangerouslySetInnerHTML={{ __html: s }} />)}</ol>;
    case 'timeline':
      if (!visual.items || visual.items.length === 0) return null;
      return <ul className="timeline">{visual.items.map((it, i) => <li key={i} dangerouslySetInnerHTML={{ __html: it }} />)}</ul>;
    case 'bars':
      if (!visual.rows || visual.rows.length === 0) return null;
      return (
        <div className="pay-bars">
          {visual.rows.map((r, i) => (
            <div className="pay-row" key={i}>
              <span className="label">{r.label}</span>
              <div className="bar" style={{ width: r.width || '100%' }}>{r.value}</div>
            </div>
          ))}
        </div>
      );
    case 'summary': {
      if (!visual.items || visual.items.length === 0) return null;
      const fit = visual.fit && (visual.fit.yes || visual.fit.no) ? visual.fit : null;
      return (
        <div className="key-summary">
          <strong>{stripEmoji(visual.heading) || '3줄 핵심 요약'}</strong>
          <ul>{visual.items.map((it, i) => <li key={i} dangerouslySetInnerHTML={{ __html: it }} />)}</ul>
          {fit && (
            <div className="key-summary-fit">
              {fit.yes && (
                <p className="fit-row fit-yes">
                  <span className="fit-label">이런 분께 맞습니다</span>
                  <span className="fit-text" dangerouslySetInnerHTML={{ __html: fit.yes }} />
                </p>
              )}
              {fit.no && (
                <p className="fit-row fit-no">
                  <span className="fit-label">이런 경우에는 맞지 않습니다</span>
                  <span className="fit-text" dangerouslySetInnerHTML={{ __html: fit.no }} />
                </p>
              )}
            </div>
          )}
        </div>
      );
    }
    case 'calculator':
      if (!visual.config) return null;
      return <Calculator config={visual.config} />;
    case 'acqTaxCalc':
      return <AcqTaxCalculator />;
    case 'propTaxCalc':
      return <PropTaxCalculator />;
    case 'carTaxCalc':
      return <CarTaxCalculator />;
    case 'loanCalc':
      return <LoanCalculator />;
    case 'interestCalc':
      return <InterestCalculator />;
    case 'severanceCalc':
      return <SeveranceCalculator />;
    case 'salaryCalc':
      return <SalaryCalculator />;
    case 'electricityCalc':
      return <ElectricityCalculator />;
    case 'contractPowerCalc':
      return <ContractPowerCalculator />;
    case 'evChargingCalc':
      return <EvChargingCalculator />;
    case 'dccCalc':
      return <DccCalculator />;
    case 'related':
      if (!visual.items || visual.items.length === 0) return null;
      return (
        <div className="rel-cards">
          {visual.items.map((it, i) => (
            it.href
              ? <a className="rel-card" key={i} href={it.href}><strong className="rel-card-title">{it.label}</strong>{it.why && <span className="rel-card-why">{it.why}</span>}</a>
              : <div className="rel-card" key={i}><strong className="rel-card-title">{it.label}</strong>{it.why && <span className="rel-card-why">{it.why}</span>}</div>
          ))}
        </div>
      );
    case 'cards':
      if (!visual.cards || visual.cards.length === 0) return null;
      return (
        <div className="info-cards">
          {visual.cards.map((c, i) => (
            <div className="info-card" key={i}>
              <strong>{c.title}</strong>
              {c.body && <span><LinkedText text={c.body} /></span>}
            </div>
          ))}
        </div>
      );
    case 'callout':
      if (!visual.body) return null;
      return (
        <div className={`callout${visual.tone ? ' ' + visual.tone : ''}`}>
          <div dangerouslySetInnerHTML={{ __html: visual.body }} />
        </div>
      );
    case 'table': {
      if (!visual.rows || visual.rows.length === 0) return null;
      // 열 수를 CSS에 넘겨 좁은 화면에서 표가 뭉개지지 않게 최소 폭을 준다(넘치면 가로 스크롤).
      const cols = Math.max((visual.head || []).length, ...visual.rows.map((row) => row.length));
      return (
        <>
          {cols >= 3 && <p className="table-scroll-hint" aria-hidden="true">옆으로 밀면 표 전체가 보입니다</p>}
          <div className="we-scroll" data-cols={cols} tabIndex={0} role="region" aria-label="표">
            <table className="post-table">
              {visual.head && <thead><tr>{visual.head.map((h, i) => <th key={i}>{h}</th>)}</tr></thead>}
              <tbody>{visual.rows.map((row, i) => <tr key={i}>{row.map((c, j) => <td key={j} dangerouslySetInnerHTML={{ __html: c }} />)}</tr>)}</tbody>
            </table>
          </div>
        </>
      );
    }
    case 'infographic':
      if (!visual.src) return null;
      return (
        <div className="infographic-container">
          <img src={visual.src} alt={visual.alt || '인포그래픽'} className="infographic-img" loading="lazy" />
          {visual.caption && (
            <p className="infographic-caption">
              {visual.caption}
            </p>
          )}
        </div>
      );
    case 'cardnews':
      if (!visual.cards || visual.cards.length === 0) return null;
      return (
        <div className="cardnews-section">
          <div className="cardnews-header">
            <span className="cardnews-badge">
              {visual.badge || '핵심 요약'}
            </span>
            <h3 className="cardnews-heading">{visual.heading || '주요 핵심 내용 정리'}</h3>
            {visual.lead && <p className="cardnews-lead">{visual.lead}</p>}
          </div>
          <div className="cardnews-grid">
            {visual.cards.map((card, idx) => (
              <div key={idx} className="cardnews-card">
                <img src={card.src} alt={card.alt || `카드 ${idx + 1}`} className="cardnews-card-img" loading="lazy" />
                {card.title && (
                  <div className="cardnews-card-body">
                    <strong className="cardnews-card-title">{card.title}</strong>
                    {card.desc && <p className="cardnews-card-desc">{card.desc}</p>}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      );
    default:
      return null;
  }
}

// 섹션 안에서 문단·소제목·표·안내문을 원래 순서대로 섞어 쓸 때의 블록 렌더러.
// blocks가 없으면 기존 prose → visual → note 순서를 그대로 쓴다.
function Blocks({ blocks }) {
  if (!Array.isArray(blocks)) return null;
  return blocks.map((b, i) => {
    if (typeof b === 'string') {
      return (
        <Fragment key={i}>
          {b.split('\n\n').map((p, j) => <p key={j}><LinkedText text={p} /></p>)}
        </Fragment>
      );
    }
    if (!b) return null;
    if (b.h3) return <h3 key={i}>{b.h3}</h3>;
    if (b.p) {
      return (
        <Fragment key={i}>
          {b.p.split('\n\n').map((p, j) => <p key={j}><LinkedText text={p} /></p>)}
        </Fragment>
      );
    }
    if (b.note) return <p key={i} className="note-inline"><LinkedText text={b.note} /></p>;
    if (b.visual) return <Visual key={i} visual={b.visual} />;
    return null;
  });
}

function SectionContent({ sec }) {
  if (Array.isArray(sec.blocks)) return <Blocks blocks={sec.blocks} />;
  return (
    <>
      {sec.prose && sec.prose.split('\n\n').map((p, j) => <p key={j}><LinkedText text={p} /></p>)}
      <Visual visual={sec.visual} />
      {sec.note && <p className="note-inline"><LinkedText text={sec.note} /></p>}
    </>
  );
}

// 글별 계산 예시 — 숫자를 단계별로 검산할 수 있게 표로 보여준다.
// rows: [[단계, 계산식, 금액], ...], total: [라벨, 금액], columns: [선택적 열 제목]
function WorkedExample({ ex }) {
  if (!ex || !ex.rows || ex.rows.length === 0) return null;
  const columns = ex.columns || ['단계', '계산', '금액'];
  return (
    <section className="worked-example">
      <h2>{ex.heading || '숫자로 따라 해 보는 계산 예시'}</h2>
      {ex.intro && ex.intro.split('\n\n').map((p, i) => <p key={i}><LinkedText text={p} /></p>)}
      <p className="table-scroll-hint" aria-hidden="true">옆으로 밀면 표 전체가 보입니다</p>
      <div className="we-scroll" data-cols="3" tabIndex={0} role="region" aria-label="계산 예시 표">
        <table className="post-table we-table">
          <thead>
            <tr>{columns.map((c, i) => <th key={i}>{c}</th>)}</tr>
          </thead>
          <tbody>
            {ex.rows.map((r, i) => (
              <tr key={i}>
                <td>{r[0]}</td>
                <td>{r[1]}</td>
                <td className="we-amount">{r[2]}</td>
              </tr>
            ))}
            {ex.total && (
              <tr className="we-total">
                <td colSpan={2}><strong>{ex.total[0]}</strong></td>
                <td className="we-amount"><strong>{ex.total[1]}</strong></td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
      {ex.note && <p className="note-inline"><LinkedText text={ex.note} /></p>}
    </section>
  );
}

function blockText(blocks) {
  if (!Array.isArray(blocks)) return '';
  return blocks.map((b) => {
    if (typeof b === 'string') return b;
    if (!b) return '';
    if (b.h3 || b.p || b.note) return (b.h3 || '') + (b.p || '') + (b.note || '');
    const v = b.visual;
    if (!v) return '';
    if (v.type === 'table') return (v.head || []).join('') + (v.rows || []).flat().join('');
    if (v.type === 'callout') return (v.body || '').replace(/<[^>]+>/g, '');
    return (v.heading || '') + (v.lead || '') + (v.verdict || '') + (v.items || []).join('');
  }).join('');
}

// 읽기 시간 추정 (한국어 평균 500자/분 기준)
function estimateReadingTime(model) {
  let text = (model.title || '') + (model.intro || '') + blockText(model.preface);
  (model.sections || []).forEach(s => { text += (s.h2 || '') + (s.prose || '') + blockText(s.blocks); });
  (model.faq || []).forEach(f => { text += f.q + f.a; });
  if (model.workedExample) {
    text += (model.workedExample.intro || '') + (model.workedExample.note || '');
    (model.workedExample.rows || []).forEach(r => { text += r.join(''); });
  }
  const charCount = text.replace(/\s/g, '').length;
  return Math.max(3, Math.ceil(charCount / 500));
}

// 계산기 비주얼이 들어간 섹션인지 확인한다. 광고를 계산기 위젯·입력·결과 근처에 두지 않기 위한 가드.
// 계산기 광고 안전 규칙(플레이북 6장 8번): 계산 버튼·입력칸·결과 숫자 300px 안에는 광고를 두지 않고,
// 계산기 위젯과 광고는 시각적으로 분리한다. CalculatorLayout은 상단(top) 슬롯을 두지 않으며,
// midAdAfterIndex가 계산기 섹션을 건너뛰고 설명 섹션 두 개 뒤에만 mid 슬롯을 둔다.
// 자세한 내용은 docs/adsense-calculator-safety.md.
function hasCalcVisual(sec) {
  if (!sec) return false;
  if (sec.visual && /[Cc]alc$/.test(sec.visual.type)) return true;
  return Array.isArray(sec.blocks) && sec.blocks.some(b => b && b.visual && /[Cc]alc$/.test(b.visual.type));
}

// 본문 중간 광고 위치: 계산기 비주얼이 아닌 H2 섹션 두 개가 지난 뒤의 섹션 인덱스.
// 뒤에 이어지는 섹션이 없으면 광고를 넣지 않는다(-1).
function midAdAfterIndex(sections) {
  const list = sections || [];
  let seen = 0;
  for (let i = 0; i < list.length - 1; i += 1) {
    if (hasCalcVisual(list[i])) continue;
    seen += 1;
    if (seen === 2) return i;
  }
  return -1;
}

// 글 상단 메타 행 — 날짜·읽기 시간·최종 업데이트와 작성·검수 byline.
// 작성·검수 명의와 검수일(글의 lastModified)을 표시하고, 이름은 /authors 프로필로 연결한다.
function PostMetaRow({ m, readMin }) {
  const reviewDate = getReviewDate(m);
  return (
    <div className="post-meta-row">
      {m.postMeta && <span className="post-meta"><MetaText text={m.postMeta} /></span>}
      <span className="reading-time">읽기 {readMin}분</span>
      {m.lastModified && <span className="last-updated">최종 업데이트: {m.lastModified}</span>}
      <span className="editorial-byline">
        작성 <a href={authorPath(ARTICLE_AUTHOR)}>{ARTICLE_AUTHOR.name}</a> · 검수{' '}
        <a href={authorPath(ARTICLE_REVIEWER)}>{ARTICLE_REVIEWER.name}</a>
        {reviewDate ? ` · 검수일 ${reviewDate}` : ''} ·{' '}
        <a href="/editorial-policy">편집 원칙</a> · <a href="/how-we-make-money">수익 구조</a>
      </span>
      <ReadingTools />
    </div>
  );
}

// 계산기형 글: 계산기를 먼저, 설명을 뒤에 배치
function CalculatorLayout({ m, readMin }) {
  // 계산기가 들어있는 섹션을 찾아 분리
  const calcSections = (m.sections || []).filter(s => s.visual && /[Cc]alc$/.test(s.visual.type));
  const textSections = (m.sections || []).filter(s => !s.visual || !/[Cc]alc$/.test(s.visual.type));
  // 계산기형은 계산기 위젯이 글 최상단에 있어 도입부 광고를 두지 않고,
  // 설명 섹션 두 개가 지난 뒤와 FAQ 앞에만 슬롯을 둔다.
  const textMidIdx = midAdAfterIndex(textSections);

  return (
    <>
      <h1>{m.title}</h1>
      <PostMetaRow m={m} readMin={readMin} />
      <PostCalculatorActions slug={m.slug} />

      {m.statusBadge && <p className="status-badge">{stripEmoji(m.statusBadge)}</p>}

      {m.hero && (
        <div className="hero-card hero-card--calc">
          {m.hero.tag && <span className="tag"><MetaText text={stripEmoji(m.hero.tag)} /></span>}
          {m.hero.big && <p className="big" dangerouslySetInnerHTML={{ __html: m.hero.big }} />}
          {m.hero.sub && <p className="sub">{m.hero.sub}</p>}
        </div>
      )}

      {/* 계산기 페이지 상단 '이 계산기 설명 글' 카드 — 계산기 위젯 바깥에 둔다. */}
      <CalculatorGuideCard slug={m.slug} />

      {/* 계산기를 먼저 렌더 */}
      {calcSections.map((sec, i) => (
        <section key={`calc-${i}`} id={`section-calc-${i}`} className="calc-hero-section">
          <h2>{sec.h2}</h2>
          <SectionContent sec={sec} />
        </section>
      ))}

      {m.summary && <Visual visual={{ type: 'summary', ...m.summary }} />}

      {m.intro && m.intro.split('\n\n').map((p, i) => <p key={i}><LinkedText text={p} /></p>)}

      {m.heroImage && (
        <img className="hero-illust" src={m.heroImage} alt={m.heroImageAlt || m.title} width="1376" height="768" fetchPriority="high" decoding="async" />
      )}

      {/* 설명 섹션 */}
      {textSections.map((sec, i) => (
        <Fragment key={`text-${i}`}>
          <section id={`section-${i}`}>
            <h2>{sec.h2}</h2>
            <SectionContent sec={sec} />
          </section>
          {i === textMidIdx && <AdSlot position="mid" />}
        </Fragment>
      ))}
    </>
  );
}

// 가이드형 글: 목차 + 풍부한 본문 구조
function GuideLayout({ m, readMin }) {
  const sections = m.sections || [];
  const hasToc = sections.length >= 3;
  const midIdx = midAdAfterIndex(sections);
  const body = (
    <>
      {m.podcast && <PodcastPlayer {...m.podcast} />}

      {m.cardnews && <Visual visual={{ type: 'cardnews', ...m.cardnews }} />}

      {m.intro && m.intro.split('\n\n').map((p, i) => <p key={i}><LinkedText text={p} /></p>)}

      {m.preface && <Blocks blocks={m.preface} />}

      {sections.map((sec, i) => (
        <Fragment key={i}>
          <section id={`section-${i}`}>
            <h2>{sec.h2}</h2>
            <SectionContent sec={sec} />
          </section>
          {i === midIdx && <AdSlot position="mid" />}
        </Fragment>
      ))}
    </>
  );

  return (
    <>
      <h1>{m.title}</h1>
      <PostMetaRow m={m} readMin={readMin} />
      <PostCalculatorActions slug={m.slug} />

      {m.statusBadge && <p className="status-badge">{stripEmoji(m.statusBadge)}</p>}

      {m.heroImage && (
        <img className="hero-illust" src={m.heroImage} alt={m.heroImageAlt || m.title} width="1376" height="768" fetchPriority="high" decoding="async" />
      )}

      {m.hero && (
        <div className="hero-card">
          {m.hero.tag && <span className="tag"><MetaText text={stripEmoji(m.hero.tag)} /></span>}
          {m.hero.big && <p className="big" dangerouslySetInnerHTML={{ __html: m.hero.big }} />}
          {m.hero.sub && <p className="sub">{m.hero.sub}</p>}
        </div>
      )}

      {m.summary && <Visual visual={{ type: 'summary', ...m.summary }} />}

      {/* 도입부 요약 뒤 광고 슬롯(기본 꺼짐) */}
      <AdSlot position="top" />

      {hasToc ? (
        <div className="guide-layout">
          <Toc items={sections.map((sec) => sec.h2)} />
          <div className="guide-main">{body}</div>
        </div>
      ) : (
        body
      )}
    </>
  );
}

// 비교형 글: 비교 테이블/카드를 강조, 히어로 없이 깔끔한 구조
function ComparisonLayout({ m, readMin }) {
  const sections = m.sections || [];
  const midIdx = midAdAfterIndex(sections);
  // 비교형 글은 기본적으로 목차 없이 두고, model에 toc: true를 준 글만 목차를 붙인다.
  const body = (
    <>
      {m.intro && m.intro.split('\n\n').map((p, i) => <p key={i}><LinkedText text={p} /></p>)}

      {m.preface && <Blocks blocks={m.preface} />}

      {m.podcast && <PodcastPlayer {...m.podcast} />}

      {sections.map((sec, i) => (
        <Fragment key={i}>
          <section id={`section-${i}`}>
            <h2>{sec.h2}</h2>
            <SectionContent sec={sec} />
          </section>
          {i === midIdx && <AdSlot position="mid" />}
        </Fragment>
      ))}
    </>
  );

  return (
    <>
      <h1>{m.title}</h1>
      <PostMetaRow m={m} readMin={readMin} />
      <PostCalculatorActions slug={m.slug} />

      {m.statusBadge && <p className="status-badge">{stripEmoji(m.statusBadge)}</p>}

      {m.summary && <Visual visual={{ type: 'summary', ...m.summary }} />}

      {/* 도입부 요약 뒤 광고 슬롯(기본 꺼짐) */}
      <AdSlot position="top" />

      {m.heroImage && (
        <img className="hero-illust" src={m.heroImage} alt={m.heroImageAlt || m.title} width="1376" height="768" fetchPriority="high" decoding="async" />
      )}

      {m.toc && sections.length >= 3 ? (
        <div className="guide-layout">
          <Toc items={sections.map((sec) => sec.h2)} />
          <div className="guide-main">{body}</div>
        </div>
      ) : (
        body
      )}
    </>
  );
}

export default function GroundedArticle({ model }) {
  const m = model || {};
  const articleType = m.articleType || 'guide';
  const readMin = estimateReadingTime(m);
  const topic = getPrimaryTopic(m.slug);
  // 화면 브레드크럼과 BreadcrumbList 스키마가 같은 항목을 쓰도록 한 배열로 만든다.
  const breadcrumbItems = [
    { name: '홈', href: '/' },
    topic ? { name: topic.label, href: `/blog/topic/${topic.slug}` } : { name: '블로그', href: '/blog' },
    { name: m.title },
  ];

  const publishedDate = m.postMeta ? m.postMeta.split(' · ')[0] + "T00:00:00.000Z" : "2026-08-01T00:00:00.000Z";
  const modifiedDate = m.lastModified ? m.lastModified + "T00:00:00.000Z" : publishedDate;

  // Schema.org Article — author/reviewedBy는 Person(/authors 프로필 연결), publisher는 Organization 유지
  const articleSchema = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: m.title,
    datePublished: publishedDate,
    dateModified: modifiedDate,
    author: personRef(ARTICLE_AUTHOR),
    reviewedBy: personRef(ARTICLE_REVIEWER),
    publisher: {
      "@type": "Organization",
      name: "머니통",
      url: "https://moneytong.com",
      logo: { "@type": "ImageObject", url: "https://moneytong.com/favicon.svg" }
    },
    mainEntityOfPage: { "@type": "WebPage", "@id": `https://moneytong.com/blog/${m.slug || ''}` }
  };

  const faqSchema = m.faq && m.faq.length > 0 ? {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: m.faq.map(item => ({
      "@type": "Question",
      name: item.q.replace(/^Q\d+\.\s*/, ''),
      acceptedAnswer: {
        "@type": "Answer",
        text: item.a.replace(/<\/?a\b[^>]*>/gi, '')
      }
    }))
  } : null;

  return (
    <>
      <ReadingProgress />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(articleSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(buildBreadcrumbSchema(breadcrumbItems)) }} />
      {faqSchema && (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqSchema) }} />
      )}
      {/* 화면 브레드크럼은 글 본문(article) 바깥, 페이지 상단에 둔다. */}
      <Breadcrumb items={breadcrumbItems} />
      <article className={`post post--${articleType}`}>
        {/* 유형별 본문 레이아웃 분기 */}
        {articleType === 'calculator' && <CalculatorLayout m={m} readMin={readMin} />}
        {articleType === 'comparison' && <ComparisonLayout m={m} readMin={readMin} />}
        {articleType === 'guide' && <GuideLayout m={m} readMin={readMin} />}

        {/* 공통 하단 영역: FAQ, 관련글, 브릿지, 바이라인 */}
        {m.workedExample && <WorkedExample ex={m.workedExample} />}

        {/* FAQ 앞 광고 슬롯(기본 꺼짐) */}
        <AdSlot position="end" />

        {m.faq && m.faq.length > 0 && (
          <section className="faq-section">
            <h2>{m.faqHeading || '자주 묻는 질문 (FAQ)'}</h2>
            {m.faqLead && <p className="faq-lead"><LinkedText text={m.faqLead} /></p>}
            <dl className="faq-list">
              {m.faq.map((qa, i) => (
                <div key={i} className="faq-item">
                  <dt>{qa.q}</dt>
                  <dd><LinkedText text={qa.a} /></dd>
                </div>
              ))}
            </dl>
          </section>
        )}

        <PostCalculatorLinks slug={m.slug} />
        {m.related && (
          <section>
            <h2>{m.related.heading || '함께 보면 좋은 글'}</h2>
            <Visual visual={m.related.type ? m.related : { type: 'related', ...m.related }} />
          </section>
        )}

        {m.pdfDownload && (
          <section className="post-pdf-download" aria-label="체크리스트 PDF 다운로드">
            <div>
              <strong>PDF로 내려받기</strong>
              {m.pdfDownload.note && <span>{m.pdfDownload.note}</span>}
            </div>
            <a href={m.pdfDownload.href} download>{m.pdfDownload.label}</a>
          </section>
        )}

        {m.bridge && (
          <div className="bridge-box">
            {m.bridge.heading && <h3>{m.bridge.heading}</h3>}
            <p><LinkedText text={m.bridge.body} /></p>
          </div>
        )}

        {m.changelog && m.changelog.length > 0 && (
          <details className="post-changelog">
            <summary>이 글을 고친 기록</summary>
            <ul>
              {m.changelog.map((c, i) => (
                <li key={i}><b>{c.date}</b>: <LinkedText text={c.note} /></li>
              ))}
            </ul>
          </details>
        )}

        {m.byline && (
          <div className="eeat-byline">
            <strong>안내 및 출처 고지</strong>
            <LinkedText text={m.byline} />
          </div>
        )}

        {/* 글 하단 공유 바 — byline 뒤, 관련 시리즈 앞. 모든 그라운딩 글에 자동 적용된다. */}
        <ShareBar slug={m.slug} title={m.title} />

        {m.embedCode && <EmbedCodeBox slug={m.slug} />}

        <SeriesRelated slug={m.slug} />

        {/* 다음 행동: 다음/이전 글 → 새 글 받아보기(이메일 입력란 없이 RSS·안내 페이지로) */}
        <PostContinue slug={m.slug} />
        <SubscribeCta />
      </article>
    </>
  );
}
