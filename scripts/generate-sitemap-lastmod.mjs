#!/usr/bin/env node
/**
 * out/sitemap.xml의 블로그 글 lastmod를 각 글의 발행일(POST_DATES)로 맞춥니다.
 * `npm run build`의 postbuild 마지막 단계에서 실행됩니다.
 *
 * 배경: public/sitemap.xml에는 모든 URL이 같은 날짜(예: 2026-12-24)로 적혀 있어
 * "모든 글이 매번 수정됐다"는 신호가 됩니다. 검색엔진은 lastmod가 실제 수정과 다르면 신뢰를 낮춥니다.
 * 발행일을 아는 블로그 글만 발행일로 바꾸고, 나머지 URL(허브·계산기·신뢰 페이지)은 그대로 둡니다.
 * 발행 후 내용을 고친 날짜는 따로 기록하지 않으므로 발행일(보수적)을 씁니다.
 */
import fs from 'node:fs';
import path from 'node:path';
const ROOT = process.cwd();
const OUT_SITEMAP = path.join(ROOT, 'out', 'sitemap.xml');
const SERIES = path.join(ROOT, 'src', 'app', '_data', 'series.js');

if (!fs.existsSync(OUT_SITEMAP)) {
  console.error('[sitemap-lastmod] out/sitemap.xml이 없습니다. 먼저 빌드하세요.');
  process.exit(1);
}

// POST_DATES 블록만 잘라서 slug: 날짜 쌍을 읽습니다.
const seriesSrc = fs.readFileSync(SERIES, 'utf8');
const blockMatch = seriesSrc.match(/export const POST_DATES\s*=\s*\{([\s\S]*?)\n\};/);
if (!blockMatch) {
  console.error('[sitemap-lastmod] series.js에서 POST_DATES를 찾지 못했습니다.');
  process.exit(1);
}
const dates = {};
for (const m of blockMatch[1].matchAll(/['"]([a-z0-9-]+)['"]\s*:\s*['"](\d{4}-\d{2}-\d{2})['"]/g)) {
  dates[m[1]] = m[2];
}

const today = new Date().toISOString().slice(0, 10);
let xml = fs.readFileSync(OUT_SITEMAP, 'utf8');
let changed = 0;
let unknown = 0;
let total = 0;

xml = xml.replace(
  /<url><loc>https:\/\/moneytong\.com\/blog\/([a-z0-9-]+)<\/loc><lastmod>(\d{4}-\d{2}-\d{2})<\/lastmod><\/url>/g,
  (full, slug, current) => {
    total += 1;
    const pub = dates[slug];
    if (!pub) {
      unknown += 1;
      return full;
    }
    if (pub > today) return full; // 미래 날짜 방어
    if (pub === current) return full;
    changed += 1;
    return full.replace(`<lastmod>${current}</lastmod>`, `<lastmod>${pub}</lastmod>`);
  }
);

fs.writeFileSync(OUT_SITEMAP, xml);
console.log(`[sitemap-lastmod] 블로그 ${total}개 중 ${changed}개 lastmod를 발행일로 변경, 날짜 미상 ${unknown}개 유지`);
