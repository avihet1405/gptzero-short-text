# Plan, written before any scan in this study (28 Dec 2026)
Question: does GPTZero give the same opening sentences a different AI score when more of the same text follows them?
Design: 12 texts (8 human, 4 AI-written). Each is scanned twice: SHORT = its first whole sentences totalling 50-70 words;
LONG = the same opening plus the following sentences, 185-215 words in total.
Main measure: mean sentence-level "generated_prob" over the opening sentences only, SHORT vs LONG, paired by text.
Second measure: document-level AI probability, SHORT vs LONG.
Human texts: picked by a seeded random draw, one per genre, from texts published before 2020 or in the public domain. No text is swapped after its score is seen.
AI texts: written by a Claude model on request in four genres, first output used unedited.
Every scan is reported. Why we looked: in 54 earlier exploratory scans, two passages picked for high short scores fell when longer. That was a selected sample, so it is not evidence by itself.
Limits known in advance: small sample, one detector, one account, English only.

Change before any scan: the first draw included a Spanish press release, so a simple English filter was added and the whole draw was run again with the same seed.
Note before scanning: human text 4 (ACMSF code of practice) is dated 2020, not earlier. Kept, and to be stated in the write-up.

# Follow-up, decided after seeing the main results and before scanning it
All 12 texts were classified correctly at both lengths, so the follow-up asks how short a text can be. Same 12 texts, first 30 words only (this can cut a sentence).
Measure: predicted class, confidence category and document-level AI probability. All 12 reported. Exploratory.
