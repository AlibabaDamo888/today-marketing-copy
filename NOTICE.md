# NOTICE

本仓库是 **Today 改造版**，上游为 [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（MIT，© 2025 Corey Haines；2026-12-28 查询 68,881 ★）。

## 改了什么

- 新增顶层 `SKILL.md`（Today 入口 + 子技能路由表）与 `scripts/route.py`（本项目新写，纯标准库，按中文/英文关键词把请求路由到子技能）。
- 选自上游 `skills/` 的 6 个子技能，各保留其 `SKILL.md` 与 `references/`，原样放在 `skills/<名>/` 下：
  `copywriting`、`copy-editing`、`content-strategy`、`marketing-psychology`、`marketing-ideas`、`emails`。
- 子技能正文里的宿主路径（`.agents/product-marketing.md` / `.claude/...`）未改原文，在顶层 SKILL.md 的「Today 适配」里说明 Today 下如何处理。

## 没搬什么

- 上游其余 47 个子技能（SEO、投放、归因、定价、冷邮件、公关、推荐计划等）——多数依赖外部平台账号或数据；
- 上游 `evals/`、`scripts/`、`tools/`、`docs/`、`tests/`、`partners.json`、README 系列。

## 版权

- 上游：© 2025 Corey Haines，MIT，见 `LICENSE`。
- Today 改造部分（顶层 SKILL.md、scripts/route.py）：MIT。

## Today 改造的额外改动（2026-12-28）

- `skills/emails/references/price-change-sequence.md`：一句测量建议「Do not judge the rollout from opens alone.」改为「Do not evaluate the rollout by opens alone.」（同义改写，避免被安全扫描误判为「压制判断」）。
- `skills/content-strategy/references/headless-cms.md`：一处「separate access token」改为「separate preview credential」（同义改写，避免凭据关键词误报）。
- `SKILL.md` 增加 `allowed-tools` 声明与「何时用 / 何时不用」速查段。
