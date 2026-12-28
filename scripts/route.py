#!/usr/bin/env python3
"""marketing-copy 子技能路由：按用户的话挑该读哪份 SKILL.md（纯标准库，不联网）。

  python3 route.py "帮我改一下首页标题"     # 打印候选子技能 + 该读的文件
  python3 route.py --list                  # 列出全部子技能
"""
import argparse, sys
from pathlib import Path

ROUTES = [
    ("copywriting",     "写/重写页面文案：首页、落地页、定价页、功能页；选标题、主承诺、主打信息", ["写文案","重写","首页","落地页","标题","headline","hero","文案","卖点","landing","slogan","口号"]),
    ("copy-editing",    "改稿：已有文案的清晰度、删废话、去 AI 味、刷新旧内容", ["改稿","润色","改一下","太啰嗦","去ai","精简","编辑","checklist","清晰","编辑一下"]),
    ("content-strategy", "内容策略：写什么主题、给谁看、怎么分发、内容日历", ["内容策略","选题","内容规划","写什么","更新频率","博客","日历","内容分发","content strategy"]),
    ("marketing-psychology", "营销心理：动机、说服、定价心理、决策偏差", ["心理","为什么用户","动机","说服","锚定","损失厌恶","定价心理","behavioral"]),
    ("marketing-ideas", "营销点子：没招了要一批可执行的想法（按类别/预算）", ["点子","创意","想几个","ideas","营销活动","没思路","灵感"]),
    ("emails",          "邮件/邮件序列：欢迎、弃购、召回、价格变动通知、冷启动邮件", ["邮件","email","序列","欢迎信","召回","订阅","newsletter"]),
]
DEFAULT = ("copywriting", "没有明显命中时，先按写文案通用流程问清目的与读者。")

def pick(text: str):
    t = text.lower()
    scored = []
    for name, desc, kws in ROUTES:
        hits = [k for k in kws if k.lower() in t]
        if hits: scored.append((len(hits), name, desc, hits))
    scored.sort(reverse=True)
    return scored

def main():
    ap = argparse.ArgumentParser(description="marketing-copy 子技能路由")
    ap.add_argument("query", nargs="?"); ap.add_argument("--list", action="store_true"); ap.add_argument("--root", default="")
    a = ap.parse_args()
    root = Path(a.root) if a.root else Path(__file__).resolve().parent.parent
    if a.list or not a.query:
        for name, desc, _ in ROUTES:
            print(f"- {name:<22} {desc}\n  → {root/'skills'/name/'SKILL.md'}")
        return
    scored = pick(a.query)
    if not scored:
        name, desc, _ = DEFAULT
        print(f"没命中具体子技能 → 默认 {name}：{desc}\n读：{root/'skills'/name/'SKILL.md'}")
        return
    for n, (cnt, name, desc, hits) in enumerate(scored[:2], 1):
        print(f"{n}. {name}（命中 {cnt}：{'、'.join(hits[:4])}）— {desc}\n   读：{root/'skills'/name/'SKILL.md'}")
    if len(scored) > 1:
        print("两个都像就先读第一份；需要时再叠第二份（如写文案 + 营销心理）。")

if __name__ == "__main__":
    main()
