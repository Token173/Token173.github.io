# Token173 API 中转笔记 · 静态站

纯静态站点，无构建依赖、无外部 CDN、无第三方脚本。GitHub Pages 直接托管。

- 站点地址：`https://ai.token173.net/`
- 内容源：`content/*.md`（33 篇）
- 构建器：`tools/build.py`（33 篇文章 + 34 个模型详情页 + 4 篇横向对比 + 对比汇总页）
- 机器可读：`/llms.txt`、`/llms-full.txt`、`/sitemap.xml`、`/assets/search-index.json`
- 自动化：`scripts/sync_site.py` 一键重建；`scripts/indexnow.py` 与 `.github/workflows/indexnow.yml`（push 后向 IndexNow 提交变更 URL）

## 重新构建

```bash
python3 tools/build.py
```

## 站点结构

`/` 首页、`/topics/` 分类、`/articles/` 文章、`/models/` 型号索引、`/faq/` 常见问题、`/about/` 关于；附 `sitemap.xml` 与 `robots.txt`。全站纯静态 HTML，无外部依赖。

## 自定义域名

站点绑定自定义域名 `ai.token173.net`（仓库根目录 `CNAME` 文件）。

- DNS：`ai.token173.net` 添加 `CNAME` 记录指向 `Token173.github.io`，代理状态选「仅 DNS」。
- GitHub：仓库 Settings → Pages → Custom domain 填 `ai.token173.net`，HTTPS 生效后勾选 Enforce HTTPS。
- 换域名后可用 `SITE_BASE_URL=https://ai.token173.net python3 tools/build.py` 重建。

## 内容口径

内容按公开资料与实际接入过程整理，不列无来源排行、不承诺折扣或 SLA 数字。型号 ID、价格与平台规则会调整，一律以平台控制台当前公示为准。第三方中转存在数据与资金风险，站点已作提示。

站点与提交记录不包含任何个人联系方式。

## 站内导航

- 模型详情页：<https://ai.token173.net/models/>
- 横向对比：<https://ai.token173.net/compare/>
- 价格与接入：<https://token173.net>
- llms.txt：<https://ai.token173.net/llms.txt>
