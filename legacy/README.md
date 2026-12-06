# legacy/ · 历史按期脚本只读归档

> 2026-12-05 工程化改造时，把根目录 103 个「每期复制一份」的脚本集中到此处冻结。

## 这里有什么

| 类别 | 数量 | 说明 |
|---|---|---|
| `build_daily_MMDD.py` | 39 | 各期 `SECTIONS` 数据源（含 11-30 期完整 35 条） |
| `gen_html_MMDD.py` | 34 | 各期 HTML 生成脚本（相邻两期 290 行仅差 6 行） |
| `publish_MMDD.py` | 19 | 各期增量插入 index/archive 的发布脚本 |
| `_check_links_MMDD.py` | 11 | 各期硬编码 URL 列表的链接验证脚本 |
| `root-pages/*.html` | 16 | 2026-12-06 P2-1 第二步迁入的历史抓取页 / 中间产物（6.37 MB），见下 |

## `root-pages/` · 历史抓取页（2026-12-06 迁入）

从仓库根目录 `git mv` 而来的 16 个一次性页面：`arxiv_*.html`（10 个）、
`wx_article_1/2.html`（合计 5.75 MB）、`cmems_news.html`、`argo_news.html`、
`egu2026.html`、`BigQuery数据质量检查调研报告.html`。

- **迁入原因**：P2-1 把根级 HTML 改为显式白名单 `ROOT_HTML_ALLOW`（5 个功能/验证页）后，
  这些页面已从公开站点下线（Pages 转 404）；移出根目录可防止今后被通配规则再次带上线。
- **零引用**：迁入前已核查 `sitemap.xml`、`index.html` 及全仓脚本对它们均 0 处引用。
- **只移不删**：全部为 git rename，内容零改动、历史可追溯；需要时 `git mv` 回根目录即可回退。
- 同样**不属于执行入口**，`tools/build_site.py` 不会扫描 `legacy/`。

## 重要：只读，不可执行

这些脚本内部用 `ROOT = os.path.dirname(os.path.abspath(__file__))` 定位仓库根，
移到 `legacy/` 后相对路径已失效，**直接运行会找不到 `posts/` / `index.html`**。
它们保留下来是为了：

1. 复现任意历史期次的原始条目与生成逻辑（信息零丢失）；
2. 供 `tools/quality.py` 用 AST 读取历史 `SECTIONS` 做去重与回溯；
3. 作为事故取证（如 11-05 正则跨节污染、11-30 链接验证列表不同步）。

## 现在的执行入口

```bash
py -3 tools/daily.py run --date YYYY-MM-DD
```

数据源是 `data/sections/YYYY-MM-DD.json`，HTML 模板是 `tools/_template_gen_html.py`，
发布改为幂等收敛（重跑不会重复插入卡片）。**今后不要再复制新的 `build_daily_MMDD.py`。**

完整流程与规则仍以 `.workbuddy/skills/ocean-daily-report/SKILL.md` 为唯一权威源。
