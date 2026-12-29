import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from score import score

def test_good_draft():
    body = open(os.path.join(os.path.dirname(__file__), "..", "examples", "sample-draft.md"), encoding="utf-8").read()
    r = score("做网站第 1 天就卡了 4 小时，问题不在代码", body)
    assert r["score"] >= 7.5, r

def test_banned_title():
    r = score("震惊！99%的人都不知道", "随着 AI 发展，众所周知。")
    assert r["score"] < 5, r
