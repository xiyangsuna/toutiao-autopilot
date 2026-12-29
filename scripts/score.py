#!/usr/bin/env python3
"""爆款点规则预检：标题/数字/禁用词/五件套关键词。语义分仍需人工复核。"""
import argparse, re, sys

BANNED = ["震惊", "重磅", "99%", "不看后悔", "速看", "删前"]
AI_SMELL = ["随着", "众所周知", "在这个快速变化的时代", "值得注意的是"]

def score(title: str, body: str) -> dict:
    checks = []
    def add(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})
    add("标题15-25字", 15 <= len(title) <= 25, f"{len(title)}字")
    add("标题含数字/金额", bool(re.search(r"\d", title)))
    add("标题无禁用词", not any(w in title for w in BANNED),
        ",".join(w for w in BANNED if w in title))
    add("正文含真实数字", len(re.findall(r"\d+(?:\.\d+)?", body)) >= 3,
        f"{len(re.findall(chr(92)+'d+', body))}处")
    add("有踩坑/教训", any(w in body for w in ["坑", "教训", "失败", "卡了"]))
    add("有可复现步骤/建议", any(w in body for w in ["建议", "步骤", "第一", "先查"]))
    add("结尾站队问题", "？" in body[-200:] or "?" in body[-200:])
    add("开头无AI味", not any(w in body[:100] for w in AI_SMELL))
    passed = sum(c["ok"] for c in checks)
    return {"score": round(passed / len(checks) * 10, 1), "checks": checks}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--title", required=True)
    p.add_argument("--file", required=True)
    a = p.parse_args()
    body = open(a.file, encoding="utf-8").read()
    r = score(a.title, body)
    print(f"规则预检分: {r['score']}/10（参照线8.5，语义分另行复核）")
    for c in r["checks"]:
        print(("✓" if c["ok"] else "✗"), c["name"], c["detail"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
