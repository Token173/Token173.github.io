#!/usr/bin/env python3
"""重建整站：模型详情页、横向对比页、文章页、sitemap、llms.txt 与 llms-full.txt。
用法：python3 scripts/sync_site.py
"""
import os, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
env = dict(os.environ)
env.setdefault("SITE_DATE", "2027-12-31")
sys.exit(subprocess.call([sys.executable, str(ROOT / "tools" / "build.py")], env=env))
