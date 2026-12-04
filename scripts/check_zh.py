"""List machine-sounding Chinese phrases and mainland words in a text file.

Usage:  python check_zh.py draft.md
        python check_zh.py --selftest

Prints "line N: phrase  (kind)" for each hit. Exit code 1 if anything is found, 0 if clean.
Standard library only. It only reads the file; fix the text yourself.
"""
import sys

PHRASES = {
    "label": ["做什麼", "什麼時候用", "為什麼重要", "怎麼用", "先看重點", "重點整理", "一句話總結",
              "簡單來說", "一目瞭然", "快速了解", "帶你了解", "第一部分", "第二部分", "做了什麼", "什麼時候用哪個", "對決"],
    "signpost": ["以下是詳細分析", "值得一提的是", "值得注意的是", "總結一下", "讓我們一起",
                 "接下來我們來看", "以下是", "總而言之", "綜上所述", "你想深入探討嗎"],
    "inflated": ["至關重要", "典範轉移", "而那改變了一切", "最妙的地方在於", "令人震驚的是",
                 "不僅是", "更揭示了"],
    "hollow": ["在這個忙碌的城市", "快速發展的今天", "的背景下", "在這個時代"],
    "hype": ["賦能", "助力", "打造", "全方位", "深度解析", "完整指南", "乾貨", "痛點", "顆粒度",
             "底層邏輯", "超神", "革命性"],
    "mainland": ["軟件", "代碼", "视频", "視頻", "網絡", "默認", "套餐", "算法", "算力",
                 "賬號", "人工智能", "智能體", "命令行", "用户", "質量", "信息", "鏈接", "可持續",
                 "反饋", "概率", "落地", "對接"],
    "dash": ["——"],
}
# Words that are fine inside longer words, so skip those hits.
# 訪問 is left out on purpose: in Taiwan it means "interview"; only 訪問 meaning "access" (use 存取) is wrong, and a script cannot tell.
OK_CONTEXT = {"信息": ["信息素"]}


def scan(text):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for kind, words in PHRASES.items():
            for w in words:
                if w in line and not any(c in line for c in OK_CONTEXT.get(w, [])):
                    hits.append((n, w, kind))
    return hits


def selftest():
    assert scan("功能\n這個工具很有用。") == []
    got = {(n, w) for n, w, _ in scan("做什麼\n軟件很好用")}
    assert got == {(1, "做什麼"), (2, "軟件")}, got
    print("selftest ok")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--selftest":
        selftest()
        sys.exit(0)
    with open(sys.argv[1], encoding="utf-8") as f:
        found = scan(f.read())
    for n, w, kind in found:
        print(f"line {n}: {w}  ({kind})")
    print(f"{len(found)} hit(s)")
    sys.exit(1 if found else 0)
