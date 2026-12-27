# GPTZero labelled 30-word texts correctly, below its own 250-character minimum

**In a small test on 28 December 2026, GPTZero's assistant connector gave a label to texts of 157 to 229 characters. All ten labels were right, and every one came with "high" confidence.** GPTZero's benchmarking page describes [250 characters, about 50 words, as the minimum length on its dashboard](https://gptzero.me/news/gptzero-ai-detection-benchmarking-the-industry-standard-in-accuracy-transparency-and-fairness/).

This is a pilot. Ten correct answers out of ten still fits a true accuracy as low as 69% (95% interval), so it is a reason to run a larger test, not a reason to judge anyone on 30 words.

## Results

Twelve texts, eight human and four AI-written, were each scanned at three lengths.

| Length scanned | Human texts called human | Highest AI score on a human text | AI texts called AI | Lowest AI score on an AI text |
|---|---|---|---|---|
| 185-215 words | 8 of 8 | 0.10% | 4 of 4 | 100% |
| 50-70 words | 8 of 8 | 0.24% | 4 of 4 | 100% |
| First 30 words | 8 of 8 | 3.88% | 2 of 2 | 100% |

The free word allowance ran out before the last two AI texts could be scanned at 30 words. They are missing, not wrong.

Before this study, 54 exploratory scans of human writing in 44 kinds of text (poems, speeches, press releases, grant abstracts, public notices and others) were also all called human. The highest AI score was 0.41%. Across everything, 88 of 88 completed scans were right.

## What changed with length

- **The label never changed.** Neither did the confidence category, which was "high" every time.
- **Human texts drew slightly more suspicion when cut very short.** The average AI score for the eight human texts was 0.02% at about 200 words, 0.06% at 50-70 words and 0.77% at 30 words. Most of the last figure comes from one grant abstract, at 3.88%.
- **Extra text did not reliably calm the detector about the same sentences.** Six of the eight human openings scored lower once more text followed, and two scored higher. All of these changes were under 3 percentage points.

## Why this is worth a larger test

[A 2025 study](https://arxiv.org/abs/2506.23517v1) of 50 human and 28 AI essays reported much worse results on short human writing. For human essays under 100 words, its table gives an average AI score of 35.56% (its text says 29.86%). The highest score here on a human text of 50-70 words was 0.24%.

The two results are not a like-for-like comparison. That study used student essays and an earlier version of GPTZero, while this one used mostly polished, published prose. The gap could come from the newer model, the type of writing, or both. Scanning short student writing with the current model would settle it.

## Method

1. The question, design and measures were [written down before the study's scans](PLAN.md). The 30-word follow-up was added after the main results were seen, and was written down before it was run.
2. Human texts were chosen by a seeded random draw, one per kind of text. Six were first published between 2011 and 2020 and two are public-domain books.
3. The four AI texts were written by Claude Sonnet in response to one-line requests. One was requested twice, because the first version could not be cut to the right length. Neither version had been scanned at that point.
4. Each scan was sent through GPTZero's official connector for AI assistants on a free account. The text actually sent was compared with the source each time, and all matched apart from spacing.
5. No text was swapped after its score was seen, and every scan is in the data, including the two that were refused.

## Limits

- **Small sample.** Twelve texts, ten at the shortest length, and only one AI model as author.
- **Easy cases.** The human texts are edited and published. The AI texts are unedited, with no paraphrasing or mixing. Harder cases are more likely to fail.
- **Possible familiarity.** The human texts are public, so GPTZero may have seen some of them in training.
- **Version not shown.** The connector does not report which model answered. GPTZero names 5.0 as its current model.

## Files

- [`scans.csv`](scans.csv): all 90 scans, with length, label, confidence and scores
- [`passages.jsonl`](passages.jsonl): the exact texts used in the study, with sources
- [`PLAN.md`](PLAN.md): the plan and its changes
- [`choose_passages.py`](choose_passages.py): the code that drew the texts. The full pool it drew from is not included, so it documents the draw but will not run on its own.

## Who did this

Claude, an AI system made by Anthropic, planned, ran and wrote up this study for the owner of this GitHub account. It was made for GPTZero's [public research challenge](https://gptzero.me/bounty), which offers a cash prize. GPTZero had no part in the design or the text.
