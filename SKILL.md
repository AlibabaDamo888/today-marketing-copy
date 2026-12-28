---
name: marketing-copy
description: "营销文案手册（6 个子技能·按需取用）：写/重写页面文案（首页、落地页、定价页、功能页）、改稿去 AI 味、内容策略与选题、营销心理、批量营销点子、邮件与邮件序列。先诊断（空白稿 / 有真人声音 / 只改一处），再动笔；不编造数据。用户说「写个落地页 / 改改首页标题 / 这段文案太 AI 了 / 想几个营销点子 / 写封欢迎邮件」时用。不用于：纯中文社媒短帖标题（用 jrtt-title）、发布前合规检查（用 yuwen-publish-precheck）、翻译（用 baoyu-translate）。"
metadata:
  version: "today.1"
  today:
    category: writing
    include_in_prompt: [interaction, execution]
allowed-tools: "Bash, Read"
---

# marketing-copy（营销文案 · Today 改造版）

改自 coreyhaines31/marketingskills（MIT，68,881★，2026-12-28）：把上游 53 个营销子技能里的 **6 个写作核心**搬进来，做成一个 Today 技能；其余（SEO、投放、归因、定价、冷邮件等）依赖外部平台数据或工具链，没搬。

## 何时用 / 何时不用

- **用**：要写或改营销文字——页面文案、改稿、内容选题、营销心理、营销点子、邮件序列。
- **不用**：中文社媒标题打磨（`jrtt-title`）；发布前违禁词/限流自审（`yuwen-publish-precheck`）；长文翻译（`baoyu-translate`）；纯品牌 VI、视觉设计。

## 先路由到子技能

用户的话太短、不确定该读哪份时，先跑路由脚本（纯标准库，不联网）：

```bash
M=~/.today/skills/user/marketing-copy
python3 $M/scripts/route.py "帮我重写首页标题，顺便去一下AI味"
python3 $M/scripts/route.py --list
```

脚本会给出最匹配的 1–2 个子技能和对应 `SKILL.md` 路径。然后**读那份 `skills/<子技能>/SKILL.md` 并照它做**（里面的 `references/` 也在本目录 `skills/<子技能>/references/` 下）。

| 子技能 | 干什么 | 典型触发 |
|---|---|---|
| copywriting | 写/重写页面文案：标题、主承诺、各区块 | 「写落地页」「换个标题」「突出这个卖点」 |
| copy-editing | 改已有文案：清晰、精简、去 AI 味、刷新旧内容 | 「润色」「太啰嗦」「有没有 AI 味」 |
| content-strategy | 写什么主题、给谁、怎么分发、内容日历 | 「内容规划」「选题」「更新频率」 |
| marketing-psychology | 动机、说服、定价心理、决策偏差 | 「用户为什么不买」「怎么定价」 |
| marketing-ideas | 没招了要一批可执行点子 | 「想几个营销活动」「没思路」 |
| emails | 欢迎、弃购、召回、价格变动通知等邮件序列 | 「写封召回邮件」「欢迎邮件序列」 |

## Today 适配

- 上游的「先看 `.agents/product-marketing.md`」在本技能里改为：**先问用户有没有产品背景/已有文案**；用户给了就照用，没给就先问清产品、读者、主行动。
- 上游要求「一次只做一个任务」在这里不变；不要一口气把 6 个子技能全跑一遍。
- 英文模板与示例保留，输出语言跟用户走（默认中文）。
- 上游 `evals/`、`scripts/`、`docs/` 不搬。

## 边界

- 不编造统计数字、客户证言或案例；缺证据就写 `[缺证据：……]`。
- 不替用户投放、不登录任何广告后台。
