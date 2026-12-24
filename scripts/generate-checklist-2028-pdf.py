#!/usr/bin/env python3
"""2028년 1월 월급·연말정산 체크리스트 HTML 인쇄 페이지를 A4 1장 PDF로 출력한다.
사용: python3 scripts/generate-checklist-2028-pdf.py [출력경로]
기본 출력: public/downloads/2028-january-paycheck-checklist.pdf
"""
import os
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_DIR = os.path.join(ROOT, "scripts")
HTML_NAME = "checklist-2028-january.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    ROOT, "public", "downloads", "2028-january-paycheck-checklist.pdf"
)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
PORT = 8942

srv = subprocess.Popen(
    [sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
    cwd=HTML_DIR,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
time.sleep(1.2)
try:
    url = f"http://127.0.0.1:{PORT}/{HTML_NAME}"
    with urllib.request.urlopen(url) as r:
        print("page", r.status)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/chromium",
            args=["--no-sandbox", "--disable-dev-shm-usage"],
        )
        page = browser.new_page(viewport={"width": 794, "height": 1123})
        page.goto(url, wait_until="networkidle")
        page.emulate_media(media="print")
        page.wait_for_timeout(300)
        page.pdf(
            path=OUT,
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
        )
        browser.close()
    print("pdf", OUT, os.path.getsize(OUT), "bytes")
finally:
    srv.terminate()
    srv.wait()
