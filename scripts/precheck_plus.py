#!/usr/bin/env python3
"""precheck_plus.py — 合规哨兵预检（高级模块 M9）

在人工门禁之前先用规则筛一遍可规则化的问题，只报警、不改稿：
  1. 时效词（最近/近日/刚刚/最新…）出现但全文无日期标注
  2. 数字出现但同段无出处标注（实测/据/来源/作者自述/报道/公开数据…）
  3. 五件套关键词覆盖（任务/数字/踩坑/步骤/站队问题）
  4. 禁用词（震惊/重磅/99%/绝对化词…）
  5. 标题长度 15–25 字与四件套（数字/金额/身份/原话）命中数

用法:
  python3 scripts/precheck_plus.py --title "标题" --file draft.md
  python3 scripts/precheck_plus.py --title "标题" --text "正文……"

退出码: 0 = 无报警; 1 = 有报警（人工逐项处置，门禁表注明放行理由）。
本脚本是 scripts/score.py 的补充，不替代六维打分与人工门禁。
"""

import argparse
import re
import sys

TIMELINESS_WORDS = ["最近", "近日", "刚刚", "最新", "今天", "昨天", "本周", "本月"]
DATE_PATTERNS = [
    r"20\d{2}[-/年]\d{1,2}[-/月]\d{1,2}",
    r"20\d{2}[-/年]\d{1,2}月?",
    r"\d{1,2}月\d{1,2}日",
]
SOURCE_MARKERS = [
    "实测", "据", "来源", "作者自述", "报道", "公开数据", "官方", "公告",
    "截图", "台账", "记录显示", "未独立核验", "未获取",
]
BANNED_WORDS = [
    "震惊", "重磅", "99%", "百分百", "绝对", "第一", "最强", "史上",
    "必看", "疯了", "惊呆", "紧急通知",
]
FIVE_PARTS = {
    "真实任务": ["任务", "做了", "实测", "上手", "跑了一遍"],
    "真实数字": [],  # 由数字正则单独判定
    "踩坑": ["踩坑", "坑", "翻车", "失败", "报错", "卡住", "问题出在"],
    "可复现步骤": ["步骤", "第一步", "先", "然后", "清单", "模板"],
    "站队问题": ["你会", "你选", "还是", "？", "?", "站队", "二选一"],
}
IDENTITY_WORDS = [
    "我", "老板", "上班族", "店主", "新手", "程序员", "设计师", "运营",
    "宝妈", "学生", " freelancer", "博主", "商家",
]


def has_date(text):
    return any(re.search(p, text) for p in DATE_PATTERNS)


def check_timeliness(text):
    warnings = []
    hits = [w for w in TIMELINESS_WORDS if w in text]
    if hits and not has_date(text):
        warnings.append(
            "时效词出现但全文无日期标注: " + "、".join(sorted(set(hits)))
            + "（旧闻不写「最近」，请补日期或改长尾表述）"
        )
    return warnings


def check_numbers_sourced(text):
    warnings = []
    paragraphs = [p.strip() for p in re.split(r"\n+", text) if p.strip()]
    num_re = re.compile(r"\d+(?:\.\d+)?\s*(?:元|块|%|倍|分钟|小时|天|个|篇|字|次|人|万|亿)?")
    for i, para in enumerate(paragraphs, 1):
        nums = [m.group(0) for m in num_re.finditer(para) if re.search(r"\d{2,}", m.group(0)) or "%" in m.group(0) or "元" in m.group(0)]
        if nums and not any(m in para for m in SOURCE_MARKERS):
            warnings.append(
                f"第 {i} 段有数字但同段无出处标注: {'、'.join(nums[:4])}（请标实测/据来源/作者自述等）"
            )
    return warnings


def check_five_parts(text):
    missing = []
    for part, keywords in FIVE_PARTS.items():
        if part == "真实数字":
            if not re.search(r"\d", text):
                missing.append(part)
            continue
        if not any(k in text for k in keywords):
            missing.append(part)
    return [f"五件套可能缺项: {m}（请人工核对，凑不齐不发）" for m in missing]


def check_banned(text, title):
    warnings = []
    for w in BANNED_WORDS:
        if w in title:
            warnings.append(f"标题命中禁用词: {w}")
        elif w in text:
            warnings.append(f"正文命中禁用/绝对化词: {w}（请核对是否夸张表述）")
    return warnings


def check_title(title):
    warnings = []
    n = len(title)
    if not (15 <= n <= 25):
        warnings.append(f"标题长度 {n} 字，硬规则为 15–25 字")
    hits = []
    if re.search(r"\d", title):
        hits.append("数字")
    if re.search(r"\d+\s*(?:元|块|万|亿)", title):
        hits.append("金额")
    if any(w in title for w in IDENTITY_WORDS):
        hits.append("身份")
    if "「" in title or "“" in title or "：" in title:
        hits.append("原话/引用")
    if len(hits) < 2:
        warnings.append(f"标题四件套只命中 {len(hits)} 件（{'、'.join(hits) or '无'}），硬规则至少占二")
    return warnings


def main():
    ap = argparse.ArgumentParser(description="头条草稿合规哨兵预检（M9）")
    ap.add_argument("--title", required=True, help="文章标题")
    ap.add_argument("--file", help="草稿文件路径（Markdown/纯文本）")
    ap.add_argument("--text", help="直接传入正文文本")
    args = ap.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            body = f.read()
    elif args.text:
        body = args.text
    else:
        print("需要 --file 或 --text 提供正文", file=sys.stderr)
        return 2

    warnings = []
    warnings += check_title(args.title)
    warnings += check_timeliness(body)
    warnings += check_numbers_sourced(body)
    warnings += check_five_parts(body)
    warnings += check_banned(body, args.title)

    if warnings:
        print(f"预检报警 {len(warnings)} 项（只报警不改稿，人工逐项处置）：")
        for w in warnings:
            print("  [WARN] " + w)
        return 1
    print("预检通过：无规则报警（仍需人工门禁与六维打分）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
