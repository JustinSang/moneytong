#!/usr/bin/env python3
"""머니통 정적 빌드(out/) 콘텐츠 품질 감사.

목적: 기존 글의 반복 문구(보일러플레이트), 글별 고유 분량, 내부링크, 메타데이터,
JSON-LD 상태를 빌드 산출물에서 직접 측정해 개선 전/후를 비교한다.
외부 요청이나 추정치는 사용하지 않고, 로컬 빌드 결과만 읽는다.

사용: python3 scripts/content_audit.py [out_dir] [--json path] [--md path]
"""
import argparse
import collections
import glob
import html
import json
import os
import re
import sys


def text_of(fragment):
    s = re.sub(r"<script.*?</script>", " ", fragment, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", "\n", s)
    s = html.unescape(s)
    return "\n".join(x.strip() for x in s.split("\n") if x.strip())


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    out = []
    for p in parts:
        p = re.sub(r"\s+", " ", p).strip()
        if len(p) >= 12:
            out.append(p)
    return out


def normalize_line(s):
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^[\W_]+|[\W_]+$", "", s)
    return s


def audit(out_dir):
    pages = {}
    for path in sorted(glob.glob(os.path.join(out_dir, "blog", "*.html"))):
        slug = os.path.basename(path)[:-5]
        raw = open(path, encoding="utf-8").read()
        art = re.search(r"<article[^>]*>(.*?)</article>", raw, re.S)
        body = art.group(1) if art else ""
        art_text = text_of(body)
        # 관련 글 카드 라벨은 페이지 간에 겹치는 것이 정상인 내비게이션이므로
        # 본문 반복 문장 측정에서는 제외한다.
        body_wo_nav = re.sub(r'<div class="rel-cards">.*?</div>', ' ', body, flags=re.S)
        body_text = text_of(body_wo_nav)
        full_text = text_of(raw)
        title = re.search(r"<title>(.*?)</title>", raw, re.S)
        desc = re.search(r'<meta name="description" content="(.*?)"', raw, re.S)
        canon = re.search(r'<link rel="canonical" href="(.*?)"', raw, re.S)
        headings = [normalize_line(html.unescape(re.sub(r"<[^>]+>", "", h)))
                    for h in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", body, re.S)]
        faq_h = re.search(r'<section class="faq-section">\s*<h2>([^<]*)</h2>', body) or re.search(
            r"<h2>([^<]*)</h2>\s*<p><strong>Q1\.", body)
        rel_h = re.search(r"<h2>([^<]*)</h2>\s*<div[^>]*class=\"rel-cards\"", body)
        sum_h = re.search(r'<div class="key-summary"><strong>([^<]*)</strong>', body)
        links = re.findall(r'<a\b[^>]*href="([^"]+)"', body)
        internal = sorted(set(l for l in links if l.startswith("/blog/")))
        external = sorted(set(l for l in links if l.startswith("http")))
        jsonld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
        ld_types = []
        for j in jsonld:
            try:
                obj = json.loads(j)
                if isinstance(obj, list):
                    ld_types += [o.get("@type") for o in obj if isinstance(o, dict)]
                elif isinstance(obj, dict):
                    if "@graph" in obj:
                        ld_types += [o.get("@type") for o in obj["@graph"] if isinstance(o, dict)]
                    else:
                        ld_types.append(obj.get("@type"))
            except Exception:
                ld_types.append("INVALID")
        pages[slug] = {
            "title": html.unescape(title.group(1).strip()) if title else "",
            "description": html.unescape(desc.group(1).strip()) if desc else "",
            "canonical": canon.group(1) if canon else "",
            "article_chars": len(re.sub(r"\s", "", art_text)),
            "article_sentences": sentences(body_text),
            "headings": headings,
            "faq_heading": normalize_line(html.unescape(re.sub(r"<[^>]+>", "", faq_h.group(1)))) if faq_h else "",
            "related_heading": normalize_line(html.unescape(re.sub(r"<[^>]+>", "", rel_h.group(1)))) if rel_h else "",
            "summary_heading": normalize_line(html.unescape(re.sub(r"<[^>]+>", "", sum_h.group(1)))) if sum_h else "",
            "internal_links": internal,
            "external_links": external,
            "jsonld_types": ld_types,
            "has_save_cta": ("저장해 두세요" in art_text) or ("즐겨찾기에 저장" in art_text),
            "has_worked_example": 'class="worked-example"' in body,
            "has_changelog": 'class="post-changelog"' in body,
            "has_related_why": 'class="rel-card-why"' in body,
        }

    # 반복 문장/줄: 2개 이상 페이지에 같은 문장이 나오면 보일러플레이트로 집계
    sent_pages = collections.defaultdict(set)
    for slug, p in pages.items():
        for s in p["article_sentences"]:
            sent_pages[s].add(slug)
    repeated = {s: sorted(v) for s, v in sent_pages.items() if len(v) >= 2}

    for slug, p in pages.items():
        total = len(p["article_sentences"])
        dup = [s for s in p["article_sentences"] if len(sent_pages[s]) >= 2]
        p["repeated_sentence_count"] = len(dup)
        p["repeated_sentence_share"] = round(len(dup) / total, 4) if total else 0
        p["repeated_sentences"] = dup
        p["unique_sentence_count"] = total - len(dup)

    heading_counts = collections.Counter()
    for p in pages.values():
        for h in set(p["headings"]):
            heading_counts[h] += 1

    inbound = collections.Counter()
    for slug, p in pages.items():
        for l in p["internal_links"]:
            target = l.split("#")[0].rstrip("/").split("/")[-1]
            if target != slug:
                inbound[target] += 1

    titles = collections.Counter(p["title"] for p in pages.values())
    descs = collections.Counter(p["description"] for p in pages.values())

    summary = {
        "page_count": len(pages),
        "avg_article_chars": round(sum(p["article_chars"] for p in pages.values()) / max(1, len(pages))),
        "pages_with_repeated_sentences": sum(1 for p in pages.values() if p["repeated_sentence_count"] > 0),
        "repeated_sentence_instances": sum(p["repeated_sentence_count"] for p in pages.values()),
        "repeated_sentence_char_share": round(
            sum(len(s) * len(sent_pages[s]) for s in repeated) /
            max(1, sum(len(s) for p in pages.values() for s in p["article_sentences"])), 4),
        "distinct_faq_headings": len(set(p["faq_heading"] for p in pages.values() if p["faq_heading"])),
        "pages_with_faq_heading": sum(1 for p in pages.values() if p["faq_heading"]),
        "distinct_related_headings": len(set(p["related_heading"] for p in pages.values() if p["related_heading"])),
        "pages_with_related_heading": sum(1 for p in pages.values() if p["related_heading"]),
        "distinct_summary_headings": len(set(p["summary_heading"] for p in pages.values() if p["summary_heading"])),
        "pages_with_summary_heading": sum(1 for p in pages.values() if p["summary_heading"]),
        "pages_with_save_cta": sum(1 for p in pages.values() if p["has_save_cta"]),
        "pages_with_worked_example": sum(1 for p in pages.values() if p["has_worked_example"]),
        "pages_with_changelog": sum(1 for p in pages.values() if p["has_changelog"]),
        "pages_with_related_why": sum(1 for p in pages.values() if p["has_related_why"]),
        "pages_missing_canonical": sorted(s for s, p in pages.items() if not p["canonical"]),
        "duplicate_titles": [t for t, n in titles.items() if n > 1],
        "duplicate_descriptions": [d for d, n in descs.items() if n > 1],
        "pages_missing_description": sorted(s for s, p in pages.items() if not p["description"]),
        "pages_missing_jsonld": sorted(s for s, p in pages.items() if not p["jsonld_types"]),
        "pages_invalid_jsonld": sorted(s for s, p in pages.items() if "INVALID" in p["jsonld_types"]),
        "orphan_pages_no_inbound_internal_link": sorted(
            s for s in pages if inbound[s] == 0),
        "min_inbound_internal_links": min((inbound[s] for s in pages), default=0),
        "avg_internal_links_in_article": round(
            sum(len(p["internal_links"]) for p in pages.values()) / max(1, len(pages)), 2),
        "avg_external_links_in_article": round(
            sum(len(p["external_links"]) for p in pages.values()) / max(1, len(pages)), 2),
        "top_repeated_sentences": [
            {"count": len(v), "text": s[:120]} for s, v in
            sorted(repeated.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:15]
        ],
        "most_common_headings": [
            {"count": n, "heading": h} for h, n in heading_counts.most_common(12) if n >= 3
        ],
        "inbound_link_counts": dict(sorted(inbound.items(), key=lambda kv: kv[1])),
    }
    return {"summary": summary, "pages": pages}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir", nargs="?", default="out")
    ap.add_argument("--json")
    ap.add_argument("--md")
    args = ap.parse_args()
    result = audit(args.out_dir)
    s = result["summary"]
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    lines = [
        "# 머니통 콘텐츠 감사 결과",
        "",
        f"- 대상 페이지: {s['page_count']}개 (blog/*.html)",
        f"- 글 본문 평균 글자수(공백 제외): {s['avg_article_chars']:,}자",
        f"- 2개 이상 페이지에 반복된 문장을 가진 페이지: {s['pages_with_repeated_sentences']}개 / 반복 문장 인스턴스 {s['repeated_sentence_instances']}개",
        f"- 반복 문장이 차지하는 글자 비중: {s['repeated_sentence_char_share']*100:.2f}%",
        f"- FAQ 제목 종류: {s['distinct_faq_headings']}종 / FAQ 섹션 있는 페이지 {s['pages_with_faq_heading']}개",
        f"- 관련글 섹션 제목 종류: {s['distinct_related_headings']}종 / 섹션 있는 페이지 {s['pages_with_related_heading']}개",
        f"- 핵심 요약 제목 종류: {s['distinct_summary_headings']}종 / 요약 블록 있는 페이지 {s['pages_with_summary_heading']}개",
        f"- '저장해 두세요' 유도 문구가 있는 페이지: {s['pages_with_save_cta']}개",
        f"- 계산 예시(worked-example) 블록이 있는 페이지: {s['pages_with_worked_example']}개",
        f"- 수정 기록이 있는 페이지: {s['pages_with_changelog']}개 / 관련글에 이유 설명이 붙은 페이지: {s['pages_with_related_why']}개",
        f"- canonical 없는 페이지: {len(s['pages_missing_canonical'])}개 {s['pages_missing_canonical']}",
        f"- 설명 메타 중복: {len(s['duplicate_descriptions'])}건 / 제목 메타 중복: {len(s['duplicate_titles'])}건",
        f"- JSON-LD 없는 페이지: {s['pages_missing_jsonld']} / 파싱 실패: {s['pages_invalid_jsonld']}",
        f"- 본문 내부링크가 하나도 없는(유입 0) 페이지: {s['orphan_pages_no_inbound_internal_link']}",
        f"- 페이지당 평균 내부링크 {s['avg_internal_links_in_article']}개 / 외부(공식)링크 {s['avg_external_links_in_article']}개",
        "",
        "## 가장 많이 반복된 문장",
    ]
    for item in s["top_repeated_sentences"]:
        lines.append(f"- ({item['count']}개 페이지) {item['text']}")
    lines.append("")
    lines.append("## 3개 이상 페이지에서 반복된 소제목")
    for item in s["most_common_headings"]:
        lines.append(f"- ({item['count']}개 페이지) {item['heading']}")
    lines.append("")
    lines.append("## 페이지별 내부링크 유입 수")
    for k, v in s["inbound_link_counts"].items():
        lines.append(f"- {k}: {v}")
    md = "\n".join(lines) + "\n"
    if args.md:
        with open(args.md, "w", encoding="utf-8") as f:
            f.write(md)
    print(md)


if __name__ == "__main__":
    main()
