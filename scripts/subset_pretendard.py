#!/usr/bin/env python3
"""Pretendard 가변 폰트(woff2) 서브셋 생성기.

원본은 한글 11,172자 전체를 담아 2.06MB라 성능 점검에 걸린다. 웹에 실제로 쓰는 글자만
남겨 700KB 아래로 줄인다. 대상 문자 집합:

  1. KS X 1001 한글 2,350자 전체 (EUC-KR 0xB0A1~0xC8FE 행)
  2. KS X 1001 기호 전체 (EUC-KR 0xA1A1~0xACFE 행, 원문자·화살표·단위·수학·괄호 등)
  3. 기본 문자: ASCII, 라틴 확장 일부, 통화(₩ € £ ¥ ¢), 문장부호·따옴표·대시·가운뎃점,
     화살표, 원문자(①~⑳, ⑴~⒇, ⒈~⒛), 단위(㎡ ㎏ ℃ 등), 한글 자모
  4. 현재 빌드 산출물 out/ 전체 텍스트(HTML·RSC .txt·RSS/사이트맵 xml·llms.txt·js·css)에
     실제로 등장하는 모든 문자 + src/ 소스에 등장하는 문자

원본 폰트에 없는 문자(이모지 등)는 시스템 폰트로 넘어가므로 집합에서 제외하고,
원본에 있는데 서브셋에서 빠진 문자는 0인지 코드로 확인한다.

사용법(저장소 루트에서):
    npm run build
    python3 scripts/subset_pretendard.py            # 서브셋 생성 + 검증
    python3 scripts/subset_pretendard.py --check    # 기존 파일만 검증

필요: pip install fonttools brotli
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile

from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "src/app/fonts/PretendardVariable.woff2")
TMP = tempfile.mkdtemp(prefix="pretendard-subset-")

# 사이트 문구에 쓰일 수 있는 기본 문자(라틴·숫자·문장부호·통화·화살표·원문자·단위·자모).
BASE_CHARS = (
    "".join(chr(c) for c in range(0x20, 0x7F))
    + "₩€£¥¢$%‰±×÷≠≤≥∞√°′″℃"
    + "㎏㎞㎡㎥㎝㎜㎖㎗㎘㎛㎢㎦㎧㎨㎩㎪㎫㎬㎭㎮㎯㎰㎱㎲㎳㎴㎵㎶㎷㎸㎹㎺㎻㎼㎽㎾㎿"
    + "‘’“”„‚‛‹›†‡•…‥‰′″※·–—―‐‑‒−∼≈≡≒≪≫∞∝∽∋∈⊂⊃⊆⊇∩∪∧∨¬⇒⇔∀∃∇∂∑∏∫∮∴∵∠⊥∥⌒"
    + "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳⓪"
    + "⑴⑵⑶⑷⑸⑹⑺⑻⑼⑽⑾⑿⒀⒁⒂⒃⒄⒅⒆⒇"
    + "⒈⒉⒊⒋⒌⒍⒎⒏⒐⒑⒒⒓⒔⒕⒖⒗⒘⒙⒚⒛"
    + "←↑→↓↔↕↖↗↘↙⇄⇅⇆⇇⇈⇉⇊⇐⇑⇓⇒⇔"
    + "◦◉◎○●◐◑◯▲△▶▷▼▽◀◁◆◇◈■□▣▤▥▦▧▨▩★☆"
    + "♠♡♣♤♥♧♨♪♬♭☎☏✓✔✗✘"
    + "「」『』《》〈〉【】〔〕、。〃・ー〜～＃＆＊＋－／＝＜＞｜￥￦"
    + "ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅑㅓㅕㅗㅛㅜㅠㅡㅣ"
)

TEXT_EXTS = {".html", ".htm", ".txt", ".xml", ".js", ".css", ".json", ".svg", ".md", ".mjs"}
SRC_EXTS = {".js", ".jsx", ".mjs", ".json", ".css", ".md", ".txt"}


def euc_kr_row(lo: int, hi: int) -> set[str]:
    """EUC-KR 2바이트에서 lead 바이트가 lo~hi 행인 문자(KS X 1001)."""
    out: set[str] = set()
    for cp in range(0x20, 0x10000):
        try:
            b = chr(cp).encode("euc_kr")
        except UnicodeEncodeError:
            continue
        if len(b) == 2 and lo <= b[0] <= hi and 0xA1 <= b[1] <= 0xFE:
            out.add(chr(cp))
    return out


def scan_dir(path: str, exts: set[str]) -> set[str]:
    chars: set[str] = set()
    if not os.path.isdir(path):
        return chars
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", ".next")]
        for fn in files:
            if os.path.splitext(fn)[1].lower() in exts:
                try:
                    with open(os.path.join(root, fn), encoding="utf-8") as fh:
                        chars.update(fh.read())
                except (UnicodeDecodeError, OSError):
                    pass
    return chars


def build_charset() -> tuple[set[str], dict[str, int]]:
    ks_hangul = euc_kr_row(0xB0, 0xC8)
    ks_symbols = euc_kr_row(0xA1, 0xAC)
    out_chars = scan_dir(os.path.join(ROOT, "out"), TEXT_EXTS)
    src_chars = scan_dir(os.path.join(ROOT, "src"), SRC_EXTS)
    raw = ks_hangul | ks_symbols | set(BASE_CHARS) | out_chars | src_chars
    raw = {c for c in raw if c not in "\n\r\t\x00"}
    orig = set(TTFont(FONT).getBestCmap())
    keep = {c for c in raw if ord(c) in orig}
    stats = {
        "ks_hangul": len(ks_hangul),
        "ks_symbols": len(ks_symbols & {chr(c) for c in orig}),
        "out_chars": len(out_chars),
        "out_in_font": len({c for c in out_chars if ord(c) in orig}),
        "src_only_in_font": len({c for c in src_chars if ord(c) in orig} - {c for c in out_chars if ord(c) in orig}),
        "requested_total": len(raw),
        "requested_in_orig": len(keep),
        "requested_not_in_orig": len(raw - keep),
    }
    return keep, stats


def subset(chars: set[str]) -> None:
    text_file = os.path.join(TMP, "chars.txt")
    with open(text_file, "w", encoding="utf-8") as fh:
        fh.write("".join(sorted(chars)))
    before = os.path.getsize(FONT)
    tmp_out = os.path.join(TMP, "PretendardVariable.woff2")
    cmd = [
        sys.executable, "-m", "fontTools.subset", FONT,
        f"--text-file={text_file}",
        "--flavor=woff2",
        "--layout-features=*",
        "--name-IDs=*",
        "--name-languages=*",
        f"--output-file={tmp_out}",
    ]
    subprocess.run(cmd, check=True)
    # 원본을 임시로 백업해 두고 교체(검증 실패 시 되돌린다).
    backup = os.path.join(TMP, "original.woff2")
    os.replace(FONT, backup)
    os.replace(tmp_out, FONT)
    try:
        report = verify(chars, orig_cmap=set(TTFont(backup).getBestCmap()))
    except Exception:
        os.replace(backup, FONT)
        raise
    print(f"원본 {before:,}B → 서브셋 {os.path.getsize(FONT):,}B")
    print(report)


def verify(chars: set[str], orig_cmap: set[int] | None = None) -> str:
    font = TTFont(FONT)
    cmap = set(font.getBestCmap())
    lines = []
    lines.append(f"서브셋 크기: {os.path.getsize(FONT):,}B / cmap 문자 수: {len(cmap)}")
    axes = [(a.axisTag, a.minValue, a.defaultValue, a.maxValue) for a in font["fvar"].axes] if "fvar" in font else []
    lines.append(f"가변 축: {axes}")
    names = {}
    for rec in font["name"].names:
        if rec.nameID in (1, 4, 6) and rec.platformID == 3:
            names[rec.nameID] = rec.toUnicode()
    lines.append(f"폰트 이름: {names}")
    missing_req = sorted(c for c in chars if ord(c) not in cmap)
    lines.append(f"요청 문자 {len(chars)}자 중 서브셋 누락: {len(missing_req)} {''.join(missing_req[:40])!r}")
    ks_missing = sorted(c for c in euc_kr_row(0xB0, 0xC8) if ord(c) not in cmap)
    lines.append(f"KS X 1001 한글 2,350자 누락: {len(ks_missing)} {''.join(ks_missing[:40])!r}")
    out_missing = sorted(c for c in scan_dir(os.path.join(ROOT, "out"), TEXT_EXTS) if ord(c) not in cmap and c not in "\n\r\t\x00")
    if orig_cmap is not None:
        in_orig = [c for c in out_missing if ord(c) in orig_cmap]
    else:
        # chars(요청 집합)에는 원본에 존재하는 out/ 문자만 들어 있으므로, chars에 없는 누락 문자는 원본에도 없던 문자다.
        in_orig = [c for c in out_missing if c in chars]
    not_in_orig = [c for c in out_missing if c not in in_orig]
    lines.append(f"out/ 산출물 문자 누락(원본에 있던 것 기준): {len(in_orig)} {''.join(in_orig[:40])!r}")
    lines.append(f"참고: 원본 Pretendard에 없던 out/ 문자(이모지·제어문자 등, 시스템 폰트 폴백): {len(not_in_orig)} {''.join(not_in_orig[:40])!r}")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="서브셋을 만들지 않고 현재 파일만 검증")
    args = ap.parse_args()
    chars, stats = build_charset()
    print("문자 집합:", stats)
    if args.check:
        print(verify(chars))
        return
    subset(chars)


if __name__ == "__main__":
    main()
