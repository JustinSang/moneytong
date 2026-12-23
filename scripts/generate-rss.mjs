#!/usr/bin/env node
/**
 * 빌드된 블로그 HTML의 메타데이터와 JSON-LD 날짜를 읽어 정적 RSS 2.0 피드를 만듭니다.
 * `npm run build`의 postbuild 단계에서 실행되어 out/rss.xml을 생성합니다.
 *
 * - 제목/요약: 각 글의 <title>, <meta name="description">
 * - 날짜: Article JSON-LD의 datePublished/dateModified
 * - 날짜가 없으면 out/sitemap.xml의 lastmod 사용
 * - 정렬: dateModified(최신 수정) 우선, datePublished(발행) 보조
 * - pubDate: datePublished(발행일), 없으면 dateModified/sitemap lastmod
 */
import fs from "node:fs";
import path from "node:path";

const ROOT = process.cwd();
const OUT_DIR = path.join(ROOT, "out");
const BLOG_DIR = path.join(OUT_DIR, "blog");
const SITEMAP_PATH = path.join(OUT_DIR, "sitemap.xml");
const RSS_PATH = path.join(OUT_DIR, "rss.xml");

const SITE_URL = "https://moneytong.com";
const SITE_NAME = "머니통";
const FEED_URL = `${SITE_URL}/rss.xml`;

const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

function decodeHtml(value = "") {
  return String(value)
    .replace(/&#x([0-9a-f]+);/gi, (_, hex) => String.fromCodePoint(parseInt(hex, 16)))
    .replace(/&#(\d+);/g, (_, num) => String.fromCodePoint(Number(num)))
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&nbsp;/g, " ")
    .replace(/&amp;/g, "&");
}

function xmlEscape(value = "") {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&apos;");
}

function dateOnly(value) {
  const m = String(value || "").match(/^(\d{4}-\d{2}-\d{2})/);
  return m ? m[1] : null;
}

function parseDate(value) {
  const m = String(value || "").match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (!m) return null;
  const year = Number(m[1]);
  const month = Number(m[2]);
  const day = Number(m[3]);
  const utc = new Date(Date.UTC(year, month - 1, day));
  if (utc.getUTCFullYear() !== year || utc.getUTCMonth() !== month - 1 || utc.getUTCDate() !== day) {
    return null;
  }
  return { year, month, day, weekday: WEEKDAYS[utc.getUTCDay()] };
}

function rfc822(date) {
  const parsed = parseDate(date);
  if (!parsed) throw new Error(`유효하지 않은 날짜: ${date}`);
  return `${parsed.weekday}, ${String(parsed.day).padStart(2, "0")} ${MONTHS[parsed.month - 1]} ${parsed.year} 00:00:00 +0900`;
}

function readSitemapLastmods() {
  const map = new Map();
  if (!fs.existsSync(SITEMAP_PATH)) return map;
  const sitemap = fs.readFileSync(SITEMAP_PATH, "utf8");
  for (const match of sitemap.matchAll(/<url>([\s\S]*?)<\/url>/g)) {
    const block = match[1];
    const loc = block.match(/<loc>([^<]+)<\/loc>/)?.[1];
    const lastmod = block.match(/<lastmod>([^<]+)<\/lastmod>/)?.[1];
    if (loc && lastmod) map.set(decodeHtml(loc).trim(), dateOnly(decodeHtml(lastmod).trim()));
  }
  return map;
}

function readArticleJsonLd(raw) {
  for (const match of raw.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
    try {
      const parsed = JSON.parse(match[1]);
      const objects = Array.isArray(parsed)
        ? parsed
        : parsed?.["@graph"] && Array.isArray(parsed["@graph"])
          ? parsed["@graph"]
          : [parsed];
      const article = objects.find((obj) => obj && (obj["@type"] === "Article" || obj["@type"] === "BlogPosting"));
      if (article) return article;
    } catch {
      // 다른 JSON-LD 블록은 건너뛰고 Article 블록을 계속 찾습니다.
    }
  }
  return null;
}

function readArticle(slug, filePath, lastmodByUrl) {
  const raw = fs.readFileSync(filePath, "utf8");
  const titleMatch = raw.match(/<title>([\s\S]*?)<\/title>/);
  const descMatch = raw.match(/<meta name="description" content="([^"]*)"/);
  if (!titleMatch || !descMatch) {
    throw new Error(`${slug}: <title> 또는 <meta name="description">이 없습니다.`);
  }

  const title = decodeHtml(titleMatch[1]).replace(/\s*\|\s*머니통\s*$/, "").trim();
  const description = decodeHtml(descMatch[1]).trim();
  const article = readArticleJsonLd(raw);
  const link = `${SITE_URL}/blog/${slug}`;

  const published = dateOnly(article?.datePublished);
  const modified = dateOnly(article?.dateModified);
  const sitemapLastmod = lastmodByUrl.get(link) || null;
  const pubDate = published || modified || sitemapLastmod;
  const sortDate = modified || published || sitemapLastmod;
  if (!pubDate || !sortDate) {
    throw new Error(`${slug}: 발행일/수정일을 찾지 못했습니다.`);
  }

  return { slug, title, description, link, pubDate, sortDate };
}

if (!fs.existsSync(BLOG_DIR)) {
  throw new Error(`블로그 빌드 디렉터리가 없습니다: ${BLOG_DIR}`);
}

const lastmodByUrl = readSitemapLastmods();
const files = fs
  .readdirSync(BLOG_DIR)
  .filter((name) => name.endsWith(".html"))
  .sort();

if (files.length === 0) {
  throw new Error(`블로그 HTML이 없습니다: ${BLOG_DIR}`);
}

const items = files.map((name) => {
  const slug = name.slice(0, -".html".length);
  return readArticle(slug, path.join(BLOG_DIR, name), lastmodByUrl);
});

items.sort((a, b) => {
  if (a.sortDate !== b.sortDate) return a.sortDate < b.sortDate ? 1 : -1;
  if (a.pubDate !== b.pubDate) return a.pubDate < b.pubDate ? 1 : -1;
  return a.slug.localeCompare(b.slug);
});

const lastBuildDate = items.reduce((latest, item) => (item.sortDate > latest ? item.sortDate : latest), items[0].sortDate);

const lines = [
  '<?xml version="1.0" encoding="UTF-8"?>',
  '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
  "  <channel>",
  `    <title>${xmlEscape(SITE_NAME)}</title>`,
  `    <link>${xmlEscape(SITE_URL)}</link>`,
  `    <description>${xmlEscape("정부지원금, 환급금, 보험, 세금·생활금융 계산기까지. 머니통의 새 글을 RSS로 받아보세요.")}</description>`,
  "    <language>ko</language>",
  `    <lastBuildDate>${rfc822(lastBuildDate)}</lastBuildDate>`,
  `    <atom:link href="${xmlEscape(FEED_URL)}" rel="self" type="application/rss+xml" />`,
];

for (const item of items) {
  lines.push(
    "    <item>",
    `      <title>${xmlEscape(item.title)}</title>`,
    `      <link>${xmlEscape(item.link)}</link>`,
    `      <guid isPermaLink="true">${xmlEscape(item.link)}</guid>`,
    `      <pubDate>${rfc822(item.pubDate)}</pubDate>`,
    `      <description>${xmlEscape(item.description)}</description>`,
    "    </item>"
  );
}

lines.push("  </channel>", "</rss>", "");

fs.writeFileSync(RSS_PATH, lines.join("\n"), "utf8");
console.log(`RSS 생성 완료: ${path.relative(ROOT, RSS_PATH)} (${items.length}개 항목, 최신 수정 ${lastBuildDate})`);
