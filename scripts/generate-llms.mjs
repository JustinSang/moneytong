#!/usr/bin/env node
/**
 * 빌드된 out/ HTML에서 제목·설명을 읽어 AI 검색·답변 도구용 안내서를 만듭니다.
 * `npm run build`의 postbuild 단계에서 generate-rss.mjs 다음에 실행됩니다.
 *
 * - out/llms.txt      : 핵심 페이지만 추린 짧은 안내서(계산기 11개 + 주제 허브 6개 + 대표 글 + 핵심 사실)
 * - out/llms-full.txt : 전체 글 62개와 모든 허브 페이지를 담은 전체 목록
 *
 * 규칙: 제목과 설명은 각 페이지의 <title>, <meta name="description">에서 그대로 가져오고(추측·생성 없음),
 * out/에 실제로 만들어진 페이지만 넣습니다. 글이 늘면 스크립트를 고치지 않아도 자동으로 반영됩니다.
 */
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const OUT = path.join(ROOT, 'out');
const SITE = 'https://moneytong.com';
const UPDATED = '2026-12-24';
const BLOG_DIR = path.join(OUT, 'blog');

function decodeHtml(value = '') {
  return String(value)
    .replace(/&#x([0-9a-f]+);/gi, (_, hex) => String.fromCodePoint(parseInt(hex, 16)))
    .replace(/&#(\d+);/g, (_, num) => String.fromCodePoint(Number(num)))
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&nbsp;/g, ' ')
    .replace(/&amp;/g, '&');
}

function outFileFor(urlPath) {
  const clean = urlPath.replace(/^\/+|\/+$/g, '');
  if (!clean) return path.join(OUT, 'index.html');
  return path.join(OUT, `${clean}.html`);
}

function readMeta(file) {
  if (!fs.existsSync(file)) return null;
  const raw = fs.readFileSync(file, 'utf8');
  const titleMatch = raw.match(/<title>([\s\S]*?)<\/title>/);
  const descMatch = raw.match(/<meta name="description" content="([^"]*)"/);
  if (!titleMatch) return null;
  return {
    title: decodeHtml(titleMatch[1]).replace(/\s*\|\s*머니통\s*$/, '').trim(),
    desc: descMatch ? decodeHtml(descMatch[1]).trim() : '',
  };
}

function metaFor(urlPath) {
  const meta = readMeta(outFileFor(urlPath));
  if (!meta) return null;
  return meta;
}

function oneLine(text, max = 120) {
  const flat = String(text || '').replace(/\s+/g, ' ').trim();
  if (flat.length <= max) return flat;
  // 첫 문장이 적당한 길이면 그 문장까지만, 아니면 잘라서 말줄임.
  const cut = flat.slice(0, max);
  const lastDot = cut.lastIndexOf('. ');
  if (lastDot > 40) return cut.slice(0, lastDot + 1);
  return `${cut.replace(/[\s,·]+$/, '')}…`;
}

function assert(cond, message) {
  if (!cond) {
    console.error(`[generate-llms] ${message}`);
    process.exit(1);
  }
}

assert(fs.existsSync(OUT), 'out/ 디렉터리가 없습니다. 먼저 next build를 실행하세요.');

/* ---------- 블로그 글 목록: out/blog.html의 카테고리 순서를 그대로 사용 ---------- */
function readBlogSlugs() {
  const file = path.join(OUT, 'blog.html');
  assert(fs.existsSync(file), 'out/blog.html이 없습니다.');
  const html = fs.readFileSync(file, 'utf8');
  const parts = html.split('class="blog-cat-section"').slice(1);
  const sections = parts.map((part) => {
    const label = decodeHtml((part.match(/<h2>([\s\S]*?)<\/h2>/) || [])[1] || '').trim();
    const slugs = [...part.matchAll(/href="\/blog\/([a-z0-9-]+)"/g)].map((m) => m[1]);
    return { label, slugs: [...new Set(slugs)] };
  });
  const all = sections.flatMap((sec) => sec.slugs);
  return { sections, all };
}

const { sections: BLOG_SECTIONS, all: BLOG_SLUGS } = readBlogSlugs();
assert(BLOG_SLUGS.length > 0, 'blog.html에서 글 링크를 찾지 못했습니다.');

const POSTS = new Map();
for (const slug of BLOG_SLUGS) {
  const meta = readMeta(path.join(BLOG_DIR, `${slug}.html`));
  assert(meta, `out/blog/${slug}.html 메타데이터를 읽지 못했습니다.`);
  POSTS.set(slug, meta);
}

/* ---------- 계산기 목록: /calculators 허브 카드에서 읽는다 ---------- */
function readCalculators() {
  const meta = readMeta(outFileFor('/calculators'));
  assert(meta, 'out/calculators.html이 없습니다.');
  const html = fs.readFileSync(outFileFor('/calculators'), 'utf8');
  const list = [];
  for (const m of html.matchAll(
    /<a class="blog-post-card calculator-card" href="\/blog\/([a-z0-9-]+)">[\s\S]*?<h3>([\s\S]*?)<\/h3><p class="blog-post-card-desc">([\s\S]*?)<\/p>/g,
  )) {
    list.push({
      slug: m[1],
      name: decodeHtml(m[2]).trim(),
      desc: decodeHtml(m[3]).trim(),
    });
  }
  assert(list.length > 0, '계산기 카드를 찾지 못했습니다.');
  return list;
}
const CALCULATORS = readCalculators();

/* ---------- 주제 묶음(대표 글·전체 목록 정렬용) ---------- */
const GROUPS = [
  {
    title: '2027 세금·신고 달력과 연중 일정',
    slugs: [
      '2027-january-tax-calendar',
      '2027-march-tax-calendar',
      '2027-feb-business-status-report',
      '2027-april-vat-prepayment',
      '2027-may-comprehensive-income-tax-prep',
      '2027-july-vat-final-return',
      '2027-july-property-tax',
      '2027-september-property-tax-second-half',
      '2027-october-vat-preliminary-notice',
      '2027-august-sincerity-installment-corporate-interim',
      '2027-car-tax-prepayment',
      '2027-october-audit-tax-watchlist',
      '2027-june-fomc-exchange-rate',
      '2027-february-bok-rate-deposit-maturity',
      '2027-lunar-new-year-overseas-payment',
      '2027-may-card-point-local-voucher',
      '2027-minimum-wage',
      '2028-january-tax-calendar',
      '2028-february-tax-calendar',
      '2028-february-finance-calendar',
    ],
  },
  {
    title: '연말정산·세액공제·급여',
    slugs: [
      'year-end-tax',
      '2026-year-end-tax-changes',
      '2026-year-end-tax-refund-timing',
      '2027-year-end-tax-changes',
      '2027-year-end-tax-simplified-service',
      '2027-midyear-leaver-year-end-tax',
      '2027-november-year-end-tax-isa',
      '2027-youth-irp-16-5',
      '2027-severance-irp-transfer',
      '2027-december-13th-salary-2028-paystub',
      '2027-january-paystub',
      'salary-calculator',
      'severance-pay-calculator',
      '2027-productive-finance-isa',
      '2027-youth-future-savings-3rd',
    ],
  },
  {
    title: '건강보험·장기요양',
    slugs: [
      '2027-health-insurance-rate',
      '2027-regional-health-insurance-january',
      '2027-april-health-insurance-settlement',
      '2027-gen5-health-insurance-conversion',
      'health-insurance-dependent',
      'health-insurance-refund',
      'long-term-care-insurance',
    ],
  },
  {
    title: '연금·복지·정부지원',
    slugs: [
      'basic-pension',
      '2027-april-basic-pension-reform',
      'basic-pension-deduction',
      'national-pension',
      '2027-july-national-pension-standard-income',
      'work-incentive',
      'unemployment-benefits',
    ],
  },
  {
    title: '주택·청약·생활금융 계산기',
    slugs: [
      '2027-housing-subscription-conversion',
      '2027-jeonse-loan-guarantee-restriction',
      '2027-housing-pension-safetrust',
      'acquisition-tax-calculator',
      'property-tax-calculator',
      'loan-calculator',
      'interest-calculator',
      'dcc-calculator',
      'electricity-bill',
      'contract-power-calculator',
      'ev-charging-calculator',
      'car-tax-calculator',
      'credit-card-loss-report-guide',
    ],
  },
];

// 글이 새로 추가되면 마지막 "그 밖의 글" 묶음에 자동으로 들어간다.
const grouped = new Set(GROUPS.flatMap((g) => g.slugs).filter((slug) => POSTS.has(slug)));
const REST = BLOG_SLUGS.filter((slug) => !grouped.has(slug));
if (REST.length > 0) GROUPS.push({ title: '그 밖의 글', slugs: REST });

/* ---------- 핵심 페이지 ---------- */
const KEY_PAGES = [
  {
    path: '/calendar/2027',
    note: '2027년 1~12월 세금 신고·납부일과 제도 시행일을 월별로 모은 달력. 날짜마다 근거 글이 연결됩니다.',
  },
  {
    path: '/checklists/2027-h2',
    note: '2027년 8~12월 세금·금융 일정을 인쇄용 1~2장으로 묶은 체크리스트.',
  },
  {
    path: '/series/2027-money-guide',
    note: '세금·급여·건강보험·연금을 달력 순서로 묶은 2027년 돈 관리 시리즈 허브.',
  },
  {
    path: '/series/2027-housing-finance',
    note: '주택·대출·청약·재산세를 묶은 2027년 주거·대출 시리즈 허브.',
  },
  {
    path: '/calculators',
    note: '급여·퇴직금·대출·이자·취득세·재산세·자동차세·전기요금 등 무료 계산기 11개 모음.',
  },
  {
    path: '/widgets',
    note: '계산기 11개를 블로그·카페 HTML에 iframe 코드로 붙이는 방법(무료, 가입 없음).',
  },
  {
    path: '/subscribe',
    note: '새 글을 받아보는 방법 안내(RSS 주소, 이메일 알림 신청 메일, 즐겨찾기).',
  },
];

const TRUST_PAGES = [
  { path: '/about', note: '운영 주체(유니블솔루션), 다루는 주제, 공식 출처 우선 원칙.' },
  { path: '/editorial-policy', note: '공식 자료 확인, 기준일 표시, AI 보조 사용 범위, 정정 절차.' },
  { path: '/corrections', note: '오류 신고 방법과 수정 기록.' },
  { path: '/how-we-make-money', note: '현재 수익원(디스플레이 광고), 광고와 편집의 분리, 제휴 링크 표기, 정정 절차.' },
  { path: '/contact', note: '문의·오류 신고 연락처: support@moneytong.com.' },
];

// 주제 허브 6개(2026-12 2차 추가). /blog/topic/{slug} → out/blog/topic/{slug}.html 메타를 읽는다.
const TOPIC_HUBS = [
  { path: '/blog/topic/tax', note: '세금·연말정산·종합소득세·부가가치세·재산세·취득세 글을 모은 주제 허브.' },
  { path: '/blog/topic/insurance', note: '건강보험·장기요양보험 등 4대보험 글을 모은 주제 허브.' },
  { path: '/blog/topic/pension', note: '국민연금·기초연금·IRP·퇴직연금 글을 모은 주제 허브.' },
  { path: '/blog/topic/housing', note: '청약·전세대출·주택연금·주택세금 글을 모은 주제 허브.' },
  { path: '/blog/topic/welfare', note: '근로장려금·장학금·실업급여 등 정부지원금 글을 모은 주제 허브.' },
  { path: '/blog/topic/living', note: '급여·카드·예금·전기요금·환전 등 생활금융 글을 모은 주제 허브.' },
];

function pageLine(pathname, note, max = 120) {
  const meta = metaFor(pathname);
  if (!meta) return null;
  const text = note || meta.desc;
  return `- [${meta.title}](${SITE}${pathname}): ${oneLine(text, max)}`;
}

const KEY_FACTS = [
  '국민연금 보험료율은 2027년 1월 1일부터 10%(근로자 5%+사업주 5%)이며, 2028년 10.5%, 2029년 11%, 2030년 11.5%, 2031년 12%, 2032년 12.5%, 2033년 13%로 매년 0.5%포인트 오릅니다.',
  '2027년 건강보험료율은 7.19%로 동결됐고, 노인장기요양보험료율은 0.9994%(근로자 0.4597%)입니다.',
  '2027년 최저임금은 시간당 10,700원이며, 주 40시간 기준 월 환산액은 2,236,300원입니다.',
  '2026년 귀속 연말정산 간소화 서비스는 국세청이 2027년 1월 15일 개통 예정으로 안내했습니다(2026-12-24 기준).',
  '2027년 자동차세 연납 신청·납부 기간은 1월 16일부터 2월 1일까지입니다(1월 31일이 일요일이라 순연).',
  '5세대 실손보험 전환 할인은 2027년 5월 22일 마감입니다.',
  '청약예금·부금·저축의 주택청약종합저축 전환 기한은 2027년 9월 30일까지입니다.',
  '연금저축·IRP 세액공제 납입 마감은 매년 12월 31일이며, 2027년 귀속분은 2027년 12월 31일까지입니다.',
  '기초연금 2027년 4월 개편안(월 38만 원)은 2026-12-24 기준 국회 본회의 전입니다. 2026년 기준연금액은 월 349,700원입니다.',
  '모든 계산 결과는 참고용이며, 머니통은 세금·복지 신청을 대행하지 않습니다. 기준일은 2026-12-24이며 각 글에 출처와 기준일을 표시합니다.',
];

/* ---------- llms.txt ---------- */
const REPRESENTATIVE = [
  '2027-january-tax-calendar',
  '2027-january-paystub',
  '2026-year-end-tax-changes',
  '2027-health-insurance-rate',
  '2027-gen5-health-insurance-conversion',
  'basic-pension',
  'national-pension',
  'work-incentive',
  '2027-housing-subscription-conversion',
  'property-tax-calculator',
];

function postLine(slug, max) {
  const meta = POSTS.get(slug);
  if (!meta) return null;
  return `- [${meta.title}](${SITE}/blog/${slug}): ${oneLine(meta.desc, max)}`;
}

const llms = [];
llms.push('# 머니통 (MoneyTong)');
llms.push('');
llms.push(
  '> 대한민국 생활금융 정보 사이트. 세금·연말정산·건강보험·연금·정부지원금·주택금융을 공식 자료 기준으로 정리하고, 무료 계산기 11개와 2027년 세금 달력을 제공합니다. 모든 내용은 한국어이며 기준일은 2026-12-24입니다.',
);
llms.push('');
llms.push(
  '머니통은 회원가입 없이 읽을 수 있는 정적 정보 사이트입니다. 각 글은 국세청·법령·공공기관 자료를 출처로 밝히고 기준일과 수정 이력을 표시합니다. 이 파일은 AI 검색·답변 도구가 핵심 페이지를 빠르게 찾도록 만든 짧은 안내서입니다. 전체 글 목록은 https://moneytong.com/llms-full.txt, 새 글 피드는 https://moneytong.com/rss.xml 에 있습니다.',
);
llms.push('');
llms.push('## 계산기');
for (const c of CALCULATORS) {
  llms.push(`- [${c.name}](${SITE}/blog/${c.slug}): ${oneLine(c.desc, 110)}`);
}
llms.push('');
llms.push('## 주제별 글');
for (const p of TOPIC_HUBS) {
  const line = pageLine(p.path, p.note, 110);
  if (line) llms.push(line);
}
llms.push('');
llms.push('## 2027 세금·금융 달력과 허브');
for (const p of KEY_PAGES.slice(0, 3)) {
  const line = pageLine(p.path, p.note);
  if (line) llms.push(line);
}
llms.push('');
llms.push('## 대표 글');
for (const slug of REPRESENTATIVE) {
  const line = postLine(slug, 110);
  if (line) llms.push(line);
}
llms.push('');
llms.push('## 도구·안내');
for (const p of KEY_PAGES.slice(4)) {
  const line = pageLine(p.path, p.note);
  if (line) llms.push(line);
}
llms.push('');
llms.push('## Key Facts');
for (const fact of KEY_FACTS) llms.push(`- ${fact}`);
llms.push('');
llms.push('## 출처·운영');
for (const p of TRUST_PAGES.slice(0, 3)) {
  const line = pageLine(p.path, p.note);
  if (line) llms.push(line);
}
llms.push('');

/* ---------- llms-full.txt ---------- */
const full = [];
full.push('# 머니통 (MoneyTong) — 전체 안내서');
full.push('');
full.push(
  '> 대한민국 생활금융 정보 사이트. 세금·연말정산·건강보험·연금·정부지원금·주택금융을 공식 자료 기준으로 정리하고, 무료 계산기 11개와 2027년 세금 달력을 제공합니다. 모든 내용은 한국어이며 기준일은 2026-12-24입니다.',
);
full.push('');
full.push(
  `이 파일은 머니통의 모든 페이지(${POSTS.size}개 글, 계산기 ${CALCULATORS.length}개, 허브·안내 페이지)를 제목과 요약으로 정리한 전체 목록입니다. 요약은 각 페이지의 메타 설명을 그대로 옮겼습니다.`,
);
full.push('');
full.push('## 허브·도구 페이지');
for (const p of KEY_PAGES) {
  const line = pageLine(p.path, p.note, 200);
  if (line) full.push(line);
}
full.push('');
full.push('## 계산기');
for (const c of CALCULATORS) {
  full.push(`- [${c.name}](${SITE}/blog/${c.slug}): ${oneLine(c.desc, 200)}`);
}
full.push('');
full.push('## 주제별 글');
for (const p of TOPIC_HUBS) {
  const line = pageLine(p.path, p.note, 200);
  if (line) full.push(line);
}
full.push('');
for (const group of GROUPS) {
  const slugs = group.slugs.filter((slug) => POSTS.has(slug));
  if (slugs.length === 0) continue;
  full.push(`## ${group.title}`);
  for (const slug of slugs) full.push(postLine(slug, 220));
  full.push('');
}
full.push('## Key Facts');
for (const fact of KEY_FACTS) full.push(`- ${fact}`);
full.push('');
full.push('## 출처·운영');
for (const p of TRUST_PAGES) {
  const line = pageLine(p.path, p.note, 200);
  if (line) full.push(line);
}
full.push('');
full.push('## 안내');
full.push(
  '- 머니통은 정보 제공 사이트이며 세금 신고·복지 신청을 대행하지 않습니다. 계산 결과는 참고용이고, 실제 세액·요금·자격은 공식 기관 안내를 확인해야 합니다.',
);
full.push('- 발행·수정 이력과 출처 표기 원칙은 /editorial-policy, 정정 기록은 /corrections에 있습니다.');
full.push(`- 새 글은 ${SITE}/rss.xml 로 받아볼 수 있습니다.`);
full.push('');

/* ---------- 검증: 파일 안의 모든 URL이 out/에 실제로 존재해야 한다 ---------- */
function validate(text, name) {
  const urls = [...text.matchAll(/\((https:\/\/moneytong\.com[^)]*)\)/g)].map((m) => m[1]);
  const missing = [];
  for (const url of urls) {
    const p = url.replace('https://moneytong.com', '');
    if (p === '/llms-full.txt' || p === '/rss.xml') continue;
    const file = outFileFor(p);
    if (!fs.existsSync(file)) missing.push(url);
  }
  assert(missing.length === 0, `${name}: out/에 없는 URL ${missing.length}개 → ${missing.slice(0, 5).join(', ')}`);
  const entries = text.split('\n').filter((line) => line.startsWith('- [')).length;
  return { urls: urls.length, entries };
}

const llmsText = `${llms.join('\n')}`;
const fullText = `${full.join('\n')}`;
const a = validate(llmsText, 'llms.txt');
const b = validate(fullText, 'llms-full.txt');
// llms.txt 항목: 계산기 11 + 주제 허브 6 + 달력·허브 3 + 대표 글 10 + 도구 3 + 출처·운영 3 = 36개.
// 2026-12 2차에서 주제 허브 6개가 들어와 상한을 30에서 40으로 올렸다.
assert(a.entries >= 10 && a.entries <= 40, `llms.txt 항목 수(${a.entries})가 권장 범위(10~40)를 벗어났습니다.`);
assert(b.entries >= POSTS.size, `llms-full.txt 항목 수(${b.entries})가 글 수(${POSTS.size})보다 적습니다.`);

fs.writeFileSync(path.join(OUT, 'llms.txt'), llmsText, 'utf8');
fs.writeFileSync(path.join(OUT, 'llms-full.txt'), fullText, 'utf8');
console.log(
  `[generate-llms] out/llms.txt (${a.entries}개 항목, ${a.urls}개 URL) · out/llms-full.txt (${b.entries}개 항목, ${b.urls}개 URL) · 글 ${POSTS.size}개, 계산기 ${CALCULATORS.length}개`,
);
