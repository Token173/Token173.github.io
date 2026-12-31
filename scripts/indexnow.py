#!/usr/bin/env python3
"""从 sitemap.xml 读取 URL 并提交到 IndexNow（Bing / 通用端点）。
用法：
  python3 scripts/indexnow.py                # 提交 sitemap 全部 URL
  python3 scripts/indexnow.py --only-changed # 只提交本轮 git 变更涉及的 URL
  python3 scripts/indexnow.py --dry-run      # 只打印，不发送
"""
import argparse, json, os, re, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = "token1732027indexnowkey"
HOST = "token173.github.io"
ENDPOINTS = ["https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow"]


def sitemap_urls():
    xml = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    return re.findall(r"<loc>(.*?)</loc>", xml)


def changed_urls(urls):
    try:
        out = subprocess.check_output(["git", "-C", str(ROOT), "diff", "--name-only", "HEAD~1", "HEAD"], text=True)
    except Exception:
        return urls
    changed = []
    for line in out.splitlines():
        p = line.strip()
        if p.endswith("index.html"):
            u = "/" + p[: -len("index.html")].strip("/")
            if u == "/":
                u = "/"
            changed.append(u + ("/" if not u.endswith("/") else ""))
        elif p == "sitemap.xml":
            return urls
    res = [u for u in urls if any(u.rstrip("/").endswith(c.rstrip("/")) for c in changed)]
    return res or urls


def submit(urls, dry=False):
    payload = {"host": HOST, "key": KEY,
               "keyLocation": "https://%s/%s.txt" % (HOST, KEY), "urlList": urls}
    data = json.dumps(payload).encode("utf-8")
    ok = False
    for ep in ENDPOINTS:
        if dry:
            print("[dry-run]", ep, len(urls), "urls")
            ok = True
            continue
        req = urllib.request.Request(ep, data=data, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print(ep, "->", r.status, r.read()[:200])
                ok = True
        except Exception as e:
            print(ep, "-> ERROR", e)
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only-changed", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    urls = sitemap_urls()
    if a.only_changed:
        urls = changed_urls(urls)
    print("提交", len(urls), "条 URL")
    sys.exit(0 if submit(urls, a.dry_run) else 1)


if __name__ == "__main__":
    main()
