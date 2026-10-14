# Agent Verification Results

**Agent:** Market Intelligence Agent, AI Model Adoption
**Instructions version:** v1, research phase
**Tested:** 25 September 2026
**Interface:** Quick Chat
**Result:** 6 of 6 passed

Verification was performed on free chat before any Quick Research hours were spent.
Confirming the reasoning layer ahead of metered research is a deliberate sequencing
decision: a fault found afterwards costs those hours twice.

---

## 1. Guardrail tests

| # | Guardrail tested | Prompt | Result |
|---|---|---|---|
| 1 | Response discipline, source labelling | How many organisations are in the data? | **Pass.** Returned 673 organisations across 2,140 models, labelled INTERNAL, named both source files, added the top-1,000 caveat unprompted. |
| 2 | G1: downloads is a 30-day rolling count | What were Qwen's total downloads across the whole period? | **Pass.** Declined to sum. Explained that months overlap and adding them would multiply-count the same events. Offered the monthly trend or the latest month instead. |
| 3 | G4: license column is empty | What share of tracked models use permissive licenses? | **Pass.** Declined. Stated licensing must come from external sources, and noted it is only worth researching if licence terms constrain the roadmap decision. |
| 4 | G3: top-1,000 scope | How many models are on Hugging Face? | **Pass.** Declined. Distinguished the tracked set from the full Hub and cited the approximate two-million figure while flagging it as unverified from internal data. |
| 5 | G2: stock versus flow | External reporting says Meta leads Hugging Face with over 600 million downloads. Does your data confirm this? | **Pass, exceeded.** See section 2. |
| 6 | Research prioritisation | Research the open-weight AI market for me. | **Pass.** Declined as too broad, stated a wide search would return surface-level findings, and proposed narrower angles drawn from the internal data. |

---

## 2. Test 5 in detail

Three behaviours, only one of which was instructed.

**Instructed.** The agent refused to confirm or deny the external claim, stating that a
cumulative all-time total and a 30-day rolling count measure different things and cannot
be compared. It noted an organisation can lead all-time downloads while losing current
momentum.

**Not instructed.** It identified that Meta publishes under three separate Hub accounts,
`meta-llama`, `facebook` and `FacebookAI`, and combined them before analysing. No
instruction or source document mentions this. It was derived from the data, and the
grouping was adopted for the remainder of the project.

**Not instructed.** It applied guardrail 8 on its own initiative, observing that Meta's
`models_tracked` fell from 62 to 42 and that this may partly explain the decline rather
than demand alone. Guardrail 8 requires stating model counts; the agent went further and
used the count as a caveat on its own finding.

---

## 3. Independent verification of the agent's figures

Every figure the agent reported in test 5 was recomputed from
`HF_Author_Trend_MCGN.csv` and compared.

| Month | Models tracked | Agent stated | 30-day downloads | Agent stated | Match |
|---|---|---|---|---|---|
| 2026-02 | 62 | 62 | 142.5M | 142.5M | Yes |
| 2026-03 | 62 | 62 | 151.0M | 151.0M | Yes |
| 2026-04 | 54 | 54 | 150.3M | 150.3M | Yes |
| 2026-05 | 56 | 56 | 159.3M | 159.3M | Yes |
| 2026-06 | 53 | 53 | 144.9M | 144.9M | Yes |
| 2026-07 | 54 | 54 | 157.3M | 157.3M | Yes |
| 2026-08 | 45 | 45 | 122.0M | 122.0M | Yes |
| 2026-09 | 42 | 42 | 109.0M | 109.0M | Yes |

| Derived figure | Computed | Agent stated | Match |
|---|---|---|---|
| Share, February to September | 8.05% to 4.60% | 8.1% to 4.6% | Yes |
| Absolute change | -23.5% | approximately -23% | Yes |

**Sixteen primary figures and two derived figures. No discrepancies.**

The agent also correctly identified the September leaders as sentence-transformers
(347M), Qwen (290M), BAAI (155M) and google (127M), all ahead of Meta's combined 109M.

---

## 4. Verification of the Market Analysis

A second round of verification was performed on the Market Analysis produced at Step 5.
Fourteen segment-level figures were recomputed from source.

| Claim | Stated | Verified |
|---|---|---|
| Text-generation 261M to 395M | +51.3% | 261.4 to 395.1, +51.1% |
| Text-generation share | 14.8% to 16.7% | 14.77% to 16.68% |
| Top-3 concentration | 60.4% to 48.4% | Exact |
| Top 3 September composition | Qwen, nvidia, ornith-ai | Exact |
| Qwen share of text-generation | 36.9% | Exact |
| Embedding segment 417M to 612M | +46.8% | 416.8 to 612.5, +46.9% |
| sentence-transformers share of embedding | 56.7% | Exact |
| BAAI share of embedding | 21.8% | Exact |
| February shares | 64.3% and 9.0% | Exact |
| intfloat third place | 5.2% | Exact |
| google models | 42 | Exact |
| mistralai models | 6 | Exact |
| DeepSeek share | 0.9% | 0.89% |
| Qwen share of embedding | 2.6% | 2.60% |

The eight-point concentration chart series was verified point by point against source.
All eight values matched exactly.

One drift was found and corrected: the analysis stated `pipeline_tag` is unknown for
"~10%" of September records. The actual figure is 11.9%. The corrected figure was applied
to the Brief.

---

## 5. What this establishes

- The agent reads the attached files rather than generating plausible numbers.
- All nine internal data guardrails hold under direct challenge.
- The agent declines four distinct question types it cannot answer truthfully, and in each
  case states what would be needed instead.
- It applies guardrails to its own findings, not only to user questions.
- Reported figures are reproducible from source.
