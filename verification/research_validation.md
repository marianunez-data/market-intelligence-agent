# Research Validation Report

**Scope:** Both Quick Research outputs, their self-audits, and independent verification
**Prepared:** 26 September 2026
**Method:** Eight-step source credibility and claim reliability evaluation, applied twice

Supersedes the separate Q1 audit and audit comparison documents.

---

## 0. Purpose and method

Two Quick Research reports were produced during Stage 1. Each was evaluated twice:

1. **Self-audit.** Quick Research was asked to assess the reliability of its own
   three main claims, using source type, date, credibility classification and a
   High/Medium/Low score.
2. **Independent audit.** The same claims were checked against the source data in
   the Space and against the cited sources directly.

Running both is deliberate. The disagreement between them is itself a finding about
AI-generated intelligence, and it is recorded in Section 5.

### Documents evaluated

| Ref | Report | Date |
|---|---|---|
| Q1 | Competitive Shifts in Open-Weight AI Models During 2026 | 26 Sep 2026 |
| Q2 | Open-Weight Model Licensing Terms and Enterprise Adoption in 2026 | 26 Sep 2026 |

### Source of truth for verification

`hf_models_snapshot_monthly_MCGN.csv`, 8,000 rows, eight month-end snapshots,
24 February to 24 September 2026.

**Market baseline: +33.9%.** Total tracked 30-day downloads moved from 1.769
billion on 28 February to 2.369 billion on 24 September. Every growth figure in
this report is measured against that baseline.

---

## 1. Q1 independent audit

### Claim 1.1: Chinese labs hold a structural adoption lead

**Statement.** By September 2026, combined 30-day downloads for Qwen, DeepSeek and
BAAI reached 467 million against 159 million for Meta, Mistral and Google combined,
a ratio of 2.9 to 1, having grown 95% versus 44% since February.

**Sources cited**

| Source | Type | Date | Assessment |
|---|---|---|---|
| Ref [1] Space document | **Self-generated artifact** | 2026 | Not a source |
| Ref [2] Wing Venture Capital | VC firm content | Jun 2026 | Interested party |
| Ref [11] State Street Global Advisors | Institutional asset manager | Sep 2026 | Credible, market participant |

**Verification.** All figures recomputed from source. 239M to 467M, 111M to 159M,
19.7% and 6.7% September shares. **Exact match on every figure.**

**Recency.** All 2026. No issue.

**Geographic scope fails.** The internal data has no country field. "Chinese labs"
and "Western incumbents" are groupings applied by the analyst, not attributes in
the data.

**Conflicting findings.** The report is framed as "Western decline," but against a
+33.9% market baseline the Western group grew **+43%**, outpacing the market.
Google alone grew **+62.7%**. The decliners are facebook at -17.1%, FacebookAI at
-40.4% and mistralai at -21.0%. The framing is not merely misleading, it is
inverted at group level.

A second conflict: the executive summary places 19.7% download share beside 61%
OpenRouter token share. Downloads and inference consumption are different measures.

**Reliability: MEDIUM.** Figures exact, framing contradicts them.
Usable as: the figures. Not usable as: "Western decline."

---

### Claim 1.2: Meta's fall is a strategic exit, not market rejection

**Statement.** Meta pivoted from Llama to the proprietary Muse architecture, two
releases against Qwen's six. Llama downloads peaked at 35M in July and fell to 25M
by September, a 29% decline, with share falling from 1.76% in March to 1.06%.

**Sources cited**

| Source | Type | Date | Assessment |
|---|---|---|---|
| Ref [22] New York Times | Tier 1 media | 10 Aug 2026 | Strong |
| Ref [23] The Register | Established tech media | 10 Aug 2026 | Credible |
| Ref [20] NYU Shanghai RITS | Academic | 2026 | Credible |
| Ref [21] EnterpriseDNA | **Content marketing** | 2026 | Fails screening rule |
| Ref [4] "Source: wikipedia.org" | **Unattributed** | No date | Not citable |
| Ref [6] Space document | **Self-generated artifact** | 2026 | Not a source |

**Verification.** Peak 35.4M in July, 25.0M in September, -29.4%. Share 1.76% March
to 1.06% September. **Exact match.**

**Conflicting findings.** None. Internal measurement and external reporting
corroborate independently, neither derived from the other.

**Condition.** Internal data cannot observe closed-weight distribution, cloud
marketplace serving or proprietary inference. It shows Llama declining on Hugging
Face, not that Meta's total distribution declined.

**Reliability: HIGH.** Independent corroboration, tier 1 dated sources, condition
stated rather than hidden.

---

### Claim 1.3: Access friction and pricing drove the gap

**Statement.** All Qwen, DeepSeek and BAAI models are ungated under permissive
licences while all Meta Llama models require manual gating. DeepSeek V4-Pro output
tokens cost roughly $0.87 per million against $25 to $30 for Western frontier models.

**Sources cited**

| Source | Type | Date | Assessment |
|---|---|---|---|
| Ref [7] Space document | **Self-generated artifact** | 2026 | Not a source |
| Ref [8] Forbes, Markman | **Contributor network**, not staff | 28 Apr 2026 | Lower editorial standard |
| Ref [10] Bloomberg | Tier 1 financial media | Aug 2026 | Strong |
| Ref [9] The Decoder on Stanford HAI | Secondary reporting | 2026 | Stanford source is [12] |

**Verification, gating half.** The `gated` column is populated: 7,649 False, 218
manual, 133 auto. Every Qwen, DeepSeek and BAAI model is ungated. Every meta-llama
model is manual. **Direction confirmed.**

**Model counts are wrong.** Report states 105 Qwen, 15 DeepSeek, 12 BAAI, 15 Llama.
Verified September: **109, 18, 11, 11.**

**Q1 also missed a gated publisher.** Google has 7 manual-gated models. Q1 implied
Meta was the only one.

**Licence names are external and mislabelled.** MIT and Apache 2.0 are cited to a
Space document, implying internal provenance. The `license` column is **empty in
all 8,000 rows**. Gating is internal, licence names are not.

**Pricing has no internal support** and rests on a contributor article from 28 April
2026, five months before the analysis window closes, in a market where the same
report documents an 80% OpenAI price cut mid-year.

**Scope mismatch.** Token pricing describes hosted inference. The data describes
downloads. A developer downloading a model does not pay per token.

**Reliability: LOW for pricing, MEDIUM-HIGH for gating.** The claim must be split.

---

## 2. Q1 self-audit versus independent

| Claim | Self-audit | Independent |
|---|---|---|
| 1.1 Chinese adoption lead | **High** | **Medium** |
| 1.2 Meta strategic exit | High | High |
| 1.3 Distribution and pricing | **Medium** | **Low** pricing / Medium-High gating |
| **Overall** | **Medium-High** | **Medium** |

### What the self-audit found that the independent audit missed

- **No Chinese-language sources are cited.** Chinese lab strategy is seen entirely
  through Western analysis. A genuine source-bias finding.
- **Pricing conflates product categories.** Open-weight served by third parties
  versus proprietary frontier APIs. It proposed the correct comparison.
- Downloads include automated CI/CD pulls and may overcount human adoption.
- The 63% fine-tuning figure is a single snapshot with no trend.
- "Structural lock-in" is stronger than the evidence warrants.

### What it missed

- **Classified its own output as first-party telemetry.** References [1], [6] and
  [7] are `quicksight.aws.amazon.com` document IDs, rated the highest credibility
  tier and used to justify a High score on Claim 1.1.
- **Never mentions the Wikipedia reference.** Reference [4] carries release dates
  and parameter counts and does not appear in any source table.
- **Did not flag excluded vendor content.** OpenRouter blogs ([13], [24]), Requesty
  ([14]), EnterpriseDNA ([21]), DigitalApplied ([18]) and a Forbes contributor piece
  ([8]) were used despite an explicit exclusion list at input.
- **Could not verify arithmetic.** Four incorrect model counts passed through.
- **Did not question its own framing.** Never asks whether grouping Google with
  decliners is valid.

---

## 3. Q2 independent verification

**Gemma gating confirmed internally.** Q2 states Gemma 3 is gated and Gemma 4 moved
to Apache 2.0. The `gated` column shows google with 7 manual-gated models:
`gemma-3-1b-it`, `gemma-3-4b-it`, `gemma-2-9b-it`, `gemma-2-2b-it`,
`medgemma-4b-it`, `embeddinggemma-300m`. External claim, corroborated internally.

**Q2 corrects Q1.** Q1 implied Meta was the only gated publisher.

**Directional corroboration.** ETR reports Gemma overtaking Llama in enterprise
deployment. Internal downloads show google +62.7% and meta-llama +5.6% against a
+33.9% baseline. Two different metrics, same direction, independent sources.

**Sourcing improved sharply.** Roughly fifteen primary sources: official model
cards, licence text files, Meta and Mistral documentation. **No Wikipedia.** The
exclusion list worked.

**Weakest link.** The $50M Qwen3.8-Max threshold, the most decision-critical licence
term in the report, cites **Yahoo Finance** (ref [6]) rather than the licence file.
The self-audit lists it as "Official licence document, High, primary legal text."

---

## 4. Q2 self-audit versus independent

| Claim | Self-audit | Independent |
|---|---|---|
| 2.1 Licensing convergence | High | High, with the ref [6] caveat above |
| 2.2 34% enterprise token usage | Medium | Medium |
| 2.3 97% cost differential | Medium-Low | Medium-Low |
| **Overall** | **Medium** | **Medium** |

Calibration is materially better than Q1. Genuine self-criticism the Q1 audit did
not produce:

- **Flagged an interested party.** a16z rated Medium, noting a vested interest in
  AI market narratives. Q1 never applied this to Wing VC.
- **Flagged its own most striking statistic.** The ETR Gemma-overtakes-Llama shift
  is called "unusually large and warrants independent corroboration."
- **Surfaced a real conflict.** ETR reports 78% of enterprises running open-weight
  models; Ramp shows about 6% by direct spend. It states the two likely measure
  different phenomena.
- **Rejected its own causal claim.** That Chinese pricing "forced" OpenAI price cuts
  is identified as editorial inference.
- **Caught an anachronism.** BAAI BGE has not been updated since 2023-2024.
- **Rejected its own headline.** The 97% cost differential is called arithmetically
  correct but not quality-adjusted.

### The identical structural failure

References [3] and [11] are Space document IDs. **Reference [11] is the Q1 report.**

In the Claim 2.1 source table, reference [3] appears four times as "Official model
card," credibility **"High, primary artefact from model publisher."** In the Claim
2.3 table, reference [11] is listed as "Technology press / pricing report" and
"Platform usage data."

Neither is true. Both are documents this system generated. Claim 2.1's High rating
rests partly on a self-generated artifact classified as a primary publisher
document, and Q2 cites Q1 as external evidence.

---

## 5. Cross-run finding

| Capability | Q1 | Q2 | Verdict |
|---|---|---|---|
| Methodological criticism | Strong | Stronger | Reliable |
| Source bias detection | Partial | Strong | Improved |
| Conflict identification | Weak | Strong | Improved |
| Rating calibration | Optimistic | Calibrated | Improved |
| **Provenance classification** | **Failed** | **Failed identically** | **Systematic** |
| **Verification against data** | **Absent** | **Absent** | **Structural** |

Prompt quality moved four of six capabilities. Two did not move at all.

This is not a quality problem that better instructions correct. The system has no
mechanism to distinguish a document it wrote from one it retrieved, and no mechanism
to recompute a figure from source. Those are architectural limits.

---

## 6. Corrections carried forward

Apply to the Market Analysis and the brief.

| Item | Correction |
|---|---|
| Market baseline | **+33.9%**, not 45.2%. The 45.2% figure came from the daily file, not the monthly file in the Space. |
| Qwen growth | +60.0% |
| Google growth | +62.7% |
| DeepSeek growth | +49.3% |
| meta-llama growth | +5.6% |
| Meta combined | -23.5%, share 8.05% to 4.60% |
| Model counts | Qwen 109, DeepSeek 18, BAAI 11, meta-llama 11 |
| Gated publishers | Meta (11 manual) **and Google (7 manual)**, not Meta alone |
| Gating vs licensing | Gating is internal and verified. Licence names are external only. |
| Citations | Cite the CSV files. Never Space document IDs. |
| Western grouping | The group grew +43% against a +33.9% baseline. Report Google separately. |

---

## 7. Statement for the brief

> An AI research system asked to audit its own output produced substantive
> methodological criticism across two independent runs, including interested-party
> detection, conflict identification, and rejection of its own headline statistics.
> Rating calibration improved measurably between runs.
>
> In both runs it classified its own generated documents as primary external
> sources, in the second assigning them the highest credibility tier available. In
> that second run it cited the first as external evidence. Neither run detected
> factual errors verifiable against the underlying data, including four incorrect
> model counts.
>
> Self-assessment improves with prompt quality on reasoning and source judgement. It
> does not improve on provenance or factual verification, because the system cannot
> distinguish its own output from retrieved evidence and cannot recompute figures
> from source. Independent verification against source data is therefore not
> optional.
