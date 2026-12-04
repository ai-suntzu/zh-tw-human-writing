---
name: zh-tw-human-writing
description: Write or edit Traditional Chinese (Taiwan) so it reads like a person wrote it, not an AI. Use for reports, newsletters, emails, proposals and meeting notes, or when asked to remove "AI 味", "寫得像人", "改成台灣用語", or to review a Chinese draft for machine-sounding phrasing. Replaces announcing headings with plain noun labels, strips stock AI phrases and mainland vocabulary, and checks a draft with a small script. Not for Simplified Chinese, marketing copy, or translation accuracy.
---

# zh-tw-human-writing

Goal: a Taiwan colleague reads the page and does not think "a machine wrote this". The fix is not a longer banned list. It is to write like a human report: plain noun labels, the fact first, the source named, an ending that gives the next step.

Evidence is thin. The sources are editorial articles and one small informal study (see `references/ai-tells.md`); nothing here was measured on Taiwan readers. Items are tagged **[S]** (a source says it) or **[G]** (general writing knowledge). Treat [G] as judgment.

## Edit lightly (added after the first test)

A blind test of the first version found the rewrite read MORE like AI than the original: it fixed the banned labels but flattened human lines. So:
- Change only what is flagged. Leave colloquial, specific lines alone (「一張看進步，一張看它和大哥們的差距」, 「三個省錢招」, 「要看清楚的一點」 style). A human line is not a defect.
- A new label must name what sits under it, not just a category: 「各模型的用途」, not 「用途」; 「Haiku 與 Sonnet 實測」, not 「結果」.
- Never add a line that describes the text (「兩個例子：…」, 「以下是…」). If a heading was announcing, delete the announcing line instead of rewriting it.
- Do not repeat the same name in adjacent sentences to restructure an opening. Keep the original order unless it is wrong.
- Question headings (「網友用它做了什麼」) and hype headings (「同價對決」) are tells too; use a noun phrase like 「網友作品」, 「成績比較」.
- If a claim has no source (「最快」), do not invent one and do not delete the claim silently: flag it to the writer in a note.

## Steps

1. **Pick the kind of document.** Report, news-style item, email, meeting notes, official letter. Open `references/report-patterns.md` for its usual labels and habits.
2. **Label with nouns.** Use 背景, 現況, 功能, 用途, 限制, 注意, 用法, 結果, 後續. Never a question or an announcement of what is coming (see the table).
3. **Lead with the fact.** First sentence: who, when, what. Then what it means. No scene-setting opener such as 「在 AI 快速發展的今天」.
4. **Name the source and the doubt.** 「據…報導」「…表示」. A vendor's own number says so. A rumour says 「傳」「外界預期」.
5. **Use concrete verbs.** 「不用重新訓練」, not 「降低遷移成本」. Say 「評估」, not 「進行評估」 (**[S]** nominalisation).
6. **End with the next step.** One line under 後續, or just stop. No 「總而言之」 recap.
7. **Run the check.** `python scripts/check_zh.py draft.md` lists banned phrases and mainland words with line numbers. Fix each, then read the draft aloud once: would a colleague say this?

## Labels: instead of this, write this

| AI-style label | Plain label |
|---|---|
| 做什麼 | 功能 |
| 什麼時候用 | 用途 |
| 為什麼重要 | 背景 or 影響 |
| 怎麼用 | 用法 |
| 先看重點 / 重點整理 / 一句話總結 | 摘要 or 結果 |
| 第一部分、第二部分 | the topic noun itself |
| 注意事項 / 風險 as a bullet pile | 限制, with one sentence each |
| 總結 / 結語 | 後續 (next step), or no section |

Why: official and business reports label sections with nouns (主旨, 說明, 摘要, 背景, 結果, 建議) **[S: 文書處理手冊, rootlaw.com.tw]**. Question and announcement labels read as chatbot scaffolding **[G]**.

## Phrases to cut

- Signposting: 以下是詳細分析、讓我們一起、接下來我們來看、值得注意的是、值得一提的是、總結一下 **[S: bnext 89827]** (the last four **[G]**).
- Inflated or dramatic: 不僅…更…、不是…而是…(more than once a piece)、而那改變了一切、最妙的地方在於、至關重要、典範轉移 **[S: bnext 89827, 90761]**.
- Hollow time frames: 在…的時代、隨著…的快速發展、在…的背景下 **[G]**.
- Flattery and check-ins in replies: 你的問題很敏銳、你並不孤單、你想深入探討嗎？ **[S: bnext 89827]**.
- Stock hype: 賦能、助力、打造、全方位、深度解析、完整指南、乾貨、痛點、顆粒度、底層邏輯 **[G]**.
- Scaffolding: 首先…其次…最後 as the spine of a whole piece **[S: huxiu]**.
- Rhythm: three parallel clauses in a row, every paragraph the same length, one idea restated three ways **[S: bnext 90761, huxiu]**.
- A chain of 的: 「OpenAI 的新的 AI 的功能」 **[G]**.
- Em dashes 「——」 and more than two dashes in a paragraph **[S: huxiu, weak signal]**.

## Taiwan words (write the left column)

軟體、程式碼、資料、影片、網路、預設、方案、演算法、運算力、存取、帳號、人工智慧、AI 代理、命令列、使用者、品質、資訊、連結、永續、回饋、機率、做為 **[S: newtalk 71102, udn 8023312]** for 品質/資訊/軟體/網路/影片/連結/永續/回饋/機率/做為; the rest **[G]**.
Avoid: 软件、代码、数据(for data)、視頻、網絡、默認、套餐、算法、算力、訪問(for access)、賬號、人工智能、智能體、命令行、用户、質量、信息、鏈接、可持續、反饋、概率、落地(for 落實)、對接(for 銜接).

## Punctuation and numbers

- Quotes 「」, inner 『』, full-width ，。：；（）、 and the closing mark inside the quote **[S: techbang 4193]**.
- Book or outlet titles 《》.
- Arabic numerals; 12 億 style for large round numbers; 新臺幣 or 美元 in running text.
- Spaces between Chinese and English or numbers: pick one habit and keep it for the whole piece. iThome writes none; several other Taiwan outlets add a half-width space **[S: observed on pages]**.
- Dates: 民國 only for official letters; otherwise 西元. Add 「美國時間」 for foreign events.

## Do not

- Do not add jargon to sound formal; keep 經查、惟、故、擬 for official letters **[G]**.
- Do not invent a source, number or quote to make a sentence sound reported.
- Do not rewrite quoted text, names, product names or numbers.
