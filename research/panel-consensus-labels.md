# Panel consensus labels for the teacher run

Ticket: "Check if panel consensus labels fit the teacher run" (map: "Decide if news themes can time trend exits"). Date: 2026-12-10.

## Source

Matthew Honnibal, "Quickly creating NER data with Vibe NLP", Explosion, 2026-11-22, https://explosion.ai/blog/agent-consensus-ner.

Coverage: the main text and Appendix 1 and 2 were read in full. Appendix 3 (decoding) and the reference list were read only as a summary. The papers that the article cites were not read.

## The method

1. **Panel.** Three or four open-weight models (Gemma 4 26B, gpt-oss 20B, Mistral Small 3.2 24B, Qwen 3.8 27B), each on one 24 GB GPU with 4-bit weights, label the same text with a short prompt. A spaCy model or a rule system can be one more panel member.
2. **Correction rules.** A coding agent reads the disagreements and writes rules that apply to each member (for example, remove a leading "the"). The agent does not read the gold labels.
3. **Consensus.** A Dawid-Skene model (Bayesian variant of Carpenter 2008, fitted with EM) learns a confusion table for each member and gives each candidate a probability for each class. This is not a vote: a member that frequently confuses two classes gets less weight on those classes.
4. **Rule member.** Patterns and word lists, made from the labels and checked on unlabeled text, become one more panel member.
5. **Yes/no review.** A person answers yes/no questions only on the items where the members disagree. The answers go into the model with a high prior weight.
6. **Decoding.** For spans that overlap, the article selects the set with the best expected F-score. This step is necessary only for span tasks.

## Results that the article reports

Entity-level F on 400 evaluation texts for each task:

| System | Hacker News (TOOL) | AG News (4 labels) |
|---|---|---|
| GPT 5.6 Sol | 0.871 | 0.926 |
| Best single open-weight model, with rules | 0.872 | 0.879 |
| Consensus | 0.907 | 0.923 |
| Consensus + yes/no answers | 0.926 (130 answers) | 0.954 (415 answers) |

- Cost during operation: approximately 1/25 of GPT 5.6 Sol (no absolute figures).
- **Three LLMs without the rule member gave a consensus of 0.831 on Hacker News. This is below the best single member (0.872).** The rule member lifted the consensus to 0.907.

## Limits that the article states

- The yes/no answers were made on the evaluation texts. Thus that gain shows the quality of the data, not generalization.
- The gold labels were made from the suggestions of the panel, which can favor the panel.
- Dawid-Skene assumes that the members make independent errors. LLMs make related errors. Related bad members can make the consensus wrong with high confidence.
- The yes/no review does not find entities that no member proposed.
- The article trains no downstream model. All figures are label quality.
- The article found no earlier paper that applies Dawid-Skene to spans.

## Assessment

The method makes sense. Dawid-Skene is a standard method from 1979 and is the basis of weak supervision. The article's own data shows the condition for a gain: **the members must make different types of error.** Three similar LLMs did not beat the best one. A member of a different type (rules) and a small quantity of human answers gave the gain. The evidence is two small tasks from one vendor, which also sells the tool, and it is not an independent test.

## What this repository already has

- `nlp_wayfinder/stage_run.py` contains a gold-anchored Dawid-Skene aggregation (Crowd-Kit) of three or four non-GPT model votes, with human development labels as the anchor. `CONTEXT.md` defines it as "Weak-supervision aggregation".
- The measurement of that fit against a majority vote and against gold is not done ("Validate the Dawid-Skene fit and the silver thresholds on development gold" is open).
- New in the article for this repository: correction rules shared by all members, a rule member, and yes/no review of disputed items only.

## Application to the reader labels

- The reader jobs are classification (passage + market -> theme; passage + theme -> stage). Step 6 is not necessary. The Dawid-Skene code in the repository applies with new class lists.
- A panel of open-weight models has no vendor terms that prevent training on its labels. It also costs less for an archive of 25 years.
- A rule member is natural here: word lists for saturation ("crowded", "priced in") and for resolution.
- A human gold set of approximately 200 to 300 passages for each reader job is necessary: it anchors the confusion tables and it measures consensus against the best single member. Without this measurement, the consensus can be worse than one member.
- The posterior probability can be kept as a soft label and as an acceptance filter.

## What it does not solve

- **Look-ahead leakage.** Each panel member knows 2015-2025. A consensus of members that know the future also knows the future. The post-cutoff window stays the only clean test.
- **The existence of the signal.** Better labels do not make a signal that is not in the text.
- **Panel disagreement is not news disagreement.** The candidate sign "disagreement" is about reports that contradict each other. Disagreement between panel members is label noise. The two must stay apart in the signal layer.
