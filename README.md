# today-marketing-copy

```yaml
skill: marketing-copy
repo: https://github.com/AlibabaDamo888/today-marketing-copy
for: Today (todayai.cn) local skill
category: writing
what: "营销文案手册：6 个子技能（文案、改稿、内容策略、营销心理、营销点子、邮件）按需取用，先诊断再动笔。"
use_when:
  - "写/重写落地页、首页、定价页文案"
  - "改稿、去 AI 味"
  - "内容选题、营销心理、营销点子、邮件序列"
not_for:
  - "中文社媒标题打磨（用 jrtt-title）"
  - "发布前合规自审（用 yuwen-publish-precheck）"
  - "长文翻译（用 baoyu-translate）"
triggers:
  - "写个落地页"
  - "改改首页标题"
  - "想几个营销点子"
  - "写封召回邮件"
skill_path: ~/.today/skills/user/marketing-copy/SKILL.md
install: |
  git clone https://github.com/AlibabaDamo888/today-marketing-copy.git ~/.today/skills/user/marketing-copy
commands:
  - "python3 ~/.today/skills/user/marketing-copy/scripts/route.py \"<你的需求>\""
  - "python3 ~/.today/skills/user/marketing-copy/scripts/route.py --list"
input: "产品/读者/主行动（或一段现有文案）"
output: "路由到的子技能路径 + 按该子技能产出的文案/改稿/点子"
runtime: "python3（标准库）；无网络"
upstream: https://github.com/coreyhaines31/marketingskills
upstream_stars: "68,881"
upstream_license: MIT
license: MIT
modified_from_upstream: true
```

> 上面这段是给 AI 读的固定摘要（字段固定、可直接解析）；下面是人读的说明。

营销文案手册：把「写/改营销文字」拆成 6 个按需取用的子技能——页面文案、改稿去 AI 味、内容策略、营销心理、营销点子、邮件序列。先诊断（空白稿 / 有真人声音 / 只改一处）再动笔，不编造数据。Today 能直接用的本地技能。

改自 [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（2026-12-28 查询：68,881 ★ · MIT）。上游有 53 个营销子技能，这里搬了 6 个写作核心，其余依赖外部平台账号或数据，没搬。

## 装上就能用

```bash
git clone https://github.com/AlibabaDamo888/today-marketing-copy.git ~/.today/skills/user/marketing-copy
```

目录名必须是 `marketing-copy`。

## 怎么用

直接说「帮我写个落地页」「改改首页标题，有点 AI 味」「想几个营销点子」「写封召回邮件」。不确定该走哪个子技能时先跑路由：

```bash
M=~/.today/skills/user/marketing-copy
python3 $M/scripts/route.py "帮我重写首页标题，顺便去一下AI味"
python3 $M/scripts/route.py --list
```

脚本打印最匹配的 1–2 个子技能和对应 `SKILL.md` 路径；然后读那份并照做。

## 6 个子技能

| 子技能 | 干什么 |
|---|---|
| copywriting | 写/重写页面文案：标题、主承诺、各区块 |
| copy-editing | 改已有文案：清晰、精简、去 AI 味、刷新旧内容 |
| content-strategy | 写什么主题、给谁、怎么分发 |
| marketing-psychology | 动机、说服、定价心理、决策偏差 |
| marketing-ideas | 没招了要一批可执行点子 |
| emails | 欢迎、弃购、召回、价格变动通知等邮件序列 |

## 实测（2026-12-28，Today Linux 沙箱）

- `route.py "帮我重写首页标题，顺便去一下AI味"` → copywriting（命中 重写/首页/标题）
- `route.py "帮我编几个营销点子"` → marketing-ideas
- `route.py --list` 列出 6 个子技能路径；纯标准库，不联网

## 目录

```
├── SKILL.md                 Today 入口 + 路由表 + Today 适配
├── scripts/route.py         关键词 → 子技能路由（本项目新增）
├── skills/                  6 个子技能（SKILL.md + references/，上游原文）
├── NOTICE.md
└── LICENSE                  上游 MIT（© 2025 Corey Haines）
```

## 限制

- 只有 6 个写作子技能；SEO、投放、归因、定价、冷邮件等没搬
- 不编造统计数字或证言，缺证据会写 `[缺证据：……]`
- 不登录广告后台、不投放

## 致谢

- 上游：[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)

## 许可证

MIT，见 `LICENSE`。
