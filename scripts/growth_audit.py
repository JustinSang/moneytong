#!/usr/bin/env python3
"""머니통 성장 감사 — 정적 빌드(out/)만 읽어 SEO·내부링크·스키마·GEO 지표를 측정한다.

외부 요청 없음. 사용: python3 scripts/growth_audit.py [out_dir] [--json path]
"""
import argparse
import collections
import glob
import html
import json
import os
import re
import sys
from urllib.parse import urlparse

SITE = "https://moneytong.com"


def strip_tags(fragment):
    s = re.sub(r"<script.*?</script>", " ", fragment, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def meta(html_text, name):
    m = re.search(
        r'<meta[^>]+name="%s"[^>]+content="([^"]*)"' % re.escape(name), html_text
    ) or re.search(
        r'<meta[^>]+content="([^"]*)"[^>]+name="%s"' % re.escape(name), html_text
    )
    return html.unescape(m.group(1)) if m else None


def attr(tag, name):
    m = re.search(r'%s="([^"]*)"' % re.escape(name), tag)
    return html.unescape(m.group(1)) if m else None


def parse_page(path, out_dir):
    raw = open(path, encoding="utf-8", errors="ignore").read()
    rel = os.path.relpath(path, out_dir)
    url_path = "/" + rel.replace(os.sep, "/")
    url_path = re.sub(r"/?index\.html$", "", url_path)
    if url_path in ("", "/index.html", "/"):
        url_path = "/"
    url_path = re.sub(r"\.html$", "", url_path)
    t = re.search(r"<title[^>]*>(.*?)</title>", raw, flags=re.S | re.I)
    title = html.unescape(t.group(1).strip()) if t else None
    canonical = None
    m = re.search(r'<link[^>]+rel="canonical"[^>]*>', raw, flags=re.I)
    if m:
        canonical = attr(m.group(0), "href")
    robots = meta(raw, "robots") or ""
    h1s = re.findall(r"<h1[\s>]", raw, flags=re.I)
    lds = re.findall(
        r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', raw, flags=re.S | re.I
    )
    types = []
    for ld in lds:
        try:
            data = json.loads(ld.strip())
        except Exception:
            types.append("INVALID_JSON")
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                t = node.get("@type")
                if isinstance(t, str):
                    types.append(t)
                elif isinstance(t, list):
                    types.extend([x for x in t if isinstance(x, str)])
                if "@graph" in node:
                    stack.extend(node["@graph"] if isinstance(node["@graph"], list) else [node["@graph"]])
            elif isinstance(node, list):
                stack.extend(node)
    main = re.search(r"<main[^>]*>(.*?)</main>", raw, flags=re.S | re.I)
    body = main.group(1) if main else raw
    text = strip_tags(body)
    words = len([w for w in re.split(r"\s+", text) if w])
    # internal links inside main content
    links = []
    for href in re.findall(r'href="([^"]+)"', body):
        if href.startswith(SITE):
            href = href[len(SITE):] or "/"
        if href.startswith("/") and not href.startswith("//"):
            clean = href.split("#")[0].split("?")[0]
            if clean:
                links.append(clean.rstrip("/") or "/")
    imgs = re.findall(r"<img[^>]*>", body, flags=re.I)
    no_alt = sum(1 for i in imgs if 'alt="' not in i or 'alt=""' in i)
    return {
        "path": url_path,
        "file": rel,
        "title": title,
        "description": meta(raw, "description"),
        "canonical": canonical,
        "robots": robots,
        "h1": len(h1s),
        "schemaTypes": sorted(set(types)),
        "jsonLdBlocks": len(lds),
        "words": words,
        "links": links,
        "imgs": len(imgs),
        "imgNoAlt": no_alt,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?", default="out")
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    out = args.out
    files = sorted(glob.glob(os.path.join(out, "**", "*.html"), recursive=True))
    pages = [parse_page(f, out) for f in files]
    by_path = {p["path"]: p for p in pages}
    sitemap_raw = open(os.path.join(out, "sitemap.xml"), encoding="utf-8").read()
    sitemap = re.findall(r"<loc>([^<]+)</loc>", sitemap_raw)
    sitemap_paths = [urlparse(u).path.rstrip("/") or "/" for u in sitemap]
    rss_path = os.path.join(out, "rss.xml")
    rss_items = []
    if os.path.exists(rss_path):
        rss_items = re.findall(r"<item>", open(rss_path, encoding="utf-8").read())

    # inbound links (content links only)
    inbound = collections.Counter()
    for p in pages:
        for target in set(p["links"]):
            inbound[target] += 1

    report = {}
    report["pages"] = len(pages)
    report["sitemapUrls"] = len(sitemap)
    report["rssItems"] = len(rss_items)
    report["llmsTxt"] = os.path.exists(os.path.join(out, "llms.txt"))
    report["robots"] = open(os.path.join(out, "robots.txt"), encoding="utf-8").read().strip()
    report["adsTxt"] = os.path.exists(os.path.join(out, "ads.txt"))

    # indexable pages not in sitemap / sitemap entries missing from build
    not_in_sitemap = [p["path"] for p in pages if p["path"] not in sitemap_paths and "noindex" not in p["robots"]]
    missing_from_build = [s for s in sitemap_paths if s not in by_path]
    report["indexableNotInSitemap"] = sorted(not_in_sitemap)
    report["sitemapMissingInBuild"] = sorted(missing_from_build)

    # titles / descriptions
    tc = collections.Counter(p["title"] for p in pages if p["title"])
    dc = collections.Counter(p["description"] for p in pages if p["description"])
    report["dupTitles"] = {k: v for k, v in tc.items() if v > 1}
    report["dupDescriptions"] = {k: v for k, v in dc.items() if v > 1}
    report["missingTitle"] = [p["path"] for p in pages if not p["title"]]
    report["missingDescription"] = [p["path"] for p in pages if not p["description"]]
    report["longTitles"] = [(p["path"], len(p["title"])) for p in pages if p["title"] and len(p["title"]) > 60]
    report["longDescriptions"] = [(p["path"], len(p["description"])) for p in pages if p["description"] and len(p["description"]) > 160]
    report["shortDescriptions"] = [(p["path"], len(p["description"])) for p in pages if p["description"] and len(p["description"]) < 50]
    report["noCanonical"] = [p["path"] for p in pages if not p["canonical"]]
    report["noindex"] = [p["path"] for p in pages if "noindex" in p["robots"]]
    report["h1NotOne"] = [(p["path"], p["h1"]) for p in pages if p["h1"] != 1 and "noindex" not in p["robots"]]

    # schema coverage
    schema_pages = collections.Counter()
    for p in pages:
        for t in p["schemaTypes"]:
            schema_pages[t] += 1
    report["schemaTypePages"] = dict(schema_pages.most_common())
    report["pagesWithoutJsonLd"] = [p["path"] for p in pages if p["jsonLdBlocks"] == 0 and "noindex" not in p["robots"]]

    # blog posts: words, inbound
    blog = [p for p in pages if p["path"].startswith("/blog/")]
    report["blogPosts"] = len(blog)
    wl = sorted((p["words"], p["path"]) for p in blog)
    report["blogWords"] = {"min": wl[0] if wl else None, "median": wl[len(wl)//2] if wl else None, "max": wl[-1] if wl else None}
    report["thinnest"] = wl[:10]
    low_in = sorted((inbound.get(p["path"], 0), p["path"]) for p in blog)
    report["lowestInboundBlog"] = low_in[:15]
    report["highestInboundBlog"] = list(reversed(low_in))[:10]
    report["orphanBlog"] = [p["path"] for p in blog if inbound.get(p["path"], 0) == 0]
    report["avgInboundBlog"] = round(sum(inbound.get(p["path"], 0) for p in blog) / max(1, len(blog)), 1)

    # broken internal links
    broken = collections.Counter()
    for p in pages:
        for target in p["links"]:
            if target not in by_path and target not in ("/rss.xml",):
                # allow static files
                fp = os.path.join(out, target.lstrip("/"))
                if not os.path.exists(fp) and not os.path.exists(fp + ".html") and not os.path.exists(os.path.join(fp, "index.html")):
                    broken[(p["path"], target)] += 1
    report["brokenInternalLinks"] = [{"from": k[0], "to": k[1]} for k in broken][:40]

    # images alt
    report["imagesNoAlt"] = sum(p["imgNoAlt"] for p in pages)
    report["imagesTotal"] = sum(p["imgs"] for p in pages)

    # home specifics
    home = by_path.get("/")
    if home:
        report["home"] = {k: home[k] for k in ("title", "description", "h1", "schemaTypes", "words", "links")}
        report["home"]["linksCount"] = len(home["links"])

    # calculators & embeds
    report["calculatorHubLinks"] = len([l for l in (by_path.get("/calculators") or {}).get("links", []) if l.startswith("/blog/")])
    report["embedPages"] = len([p for p in pages if p["path"].startswith("/embed/")])

    # non-sitemap pages list
    report["allPaths"] = sorted(p["path"] for p in pages)

    js = json.dumps(report, ensure_ascii=False, indent=1)
    if args.json:
        open(args.json, "w", encoding="utf-8").write(js)
    print(js)


if __name__ == "__main__":
    main()
