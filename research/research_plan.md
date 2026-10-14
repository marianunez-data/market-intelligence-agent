# Research Plan

Two phases, deliberately different in shape.

**Stage 1** is a broad sweep to map the landscape and explain what the internal data
shows but cannot account for. Two queries.

**Stage 2** is narrow validation, targeting the specific claims each drafted insight
rests on. Queries written only after the insights exist.

Agent hours are metered. Breadth first, precision second, nothing wasted on questions
the internal data already answers.

---

## What internal data cannot answer

| Gap | Effect |
|---|---|
| Why organisations gain or lose | Downloads show movement, never cause |
| Licensing | The license column is empty in every row |
| Enterprise versus hobbyist use | Downloads carry no user segmentation |
| Anything after 24 September 2026 | The data stops there |

Stage 1 addresses cause and constraint. The rest is handled in Stage 2 or declared as a
limitation.

---

## Stage 1: two queries

### Q1. Cause: what is moving the competitive landscape

```
What drove the competitive shifts in open-weight AI models during 2026?
Cover why Chinese labs including Alibaba Qwen, DeepSeek and BAAI gained
developer adoption, and why Western incumbents including Meta Llama and
Mistral lost ground. Include release cadence, strategy changes,
distribution shifts and dated 2026 sources.
```

**Covers:** the gainers and the decliners in one pass. The internal data shows Qwen
+73.9%, BAAI +4.11 points of share, Meta -23.5% against a market up 45.2%. This asks why,
which the data cannot say.

**Why broad:** naming every organisation separately would cost several runs for
overlapping answers. One landscape query returns the same causes with their
relationships intact.

---

### Q2. Constraint: licensing and enterprise reality

```
What are the current licence terms for the leading open-weight model
families in 2026, covering Qwen, Llama, DeepSeek, Mistral, Gemma and
BAAI BGE, and which permit unrestricted commercial redistribution by a
platform provider? Also include 2026 evidence on enterprise production
adoption of open-weight models versus proprietary APIs.
```

**Covers:** the two largest gaps in the internal data at once. The empty license column,
and the absence of any enterprise signal.

**Why it matters:** licence terms directly constrain which families a platform can
support natively. An organisation can lead on downloads and still be unsupportable.
Downloads measure developer pull, not enterprise commitment.

---

## Stage 2: narrow validation, written later

Not to be run now. These target the "what would change our mind" test for each drafted
insight. Listed here so the progression is on record.

| Insight likely to be drafted | Validation query it will need |
|---|---|
| Meta is losing developer adoption | Is the decline lost demand, or distribution moved to cloud marketplaces and direct licensing? |
| Qwen leads current adoption | Do Hub download counts reflect human developers, or CI, mirroring and benchmark traffic? |
| Retrieval infrastructure is consolidating around BAAI | Is BGE independently chosen, or the hard-coded default in major RAG frameworks? |

Each could invalidate its insight. They are run against finished claims, not before them,
which is what makes them validation rather than exploration.

---

## Source screening

| Tier | Treatment |
|---|---|
| Primary: company announcements, official docs, filings | Cite directly, High source quality |
| Industry analysis: named analysts, established publications | Cite with publication and date, Medium to High |
| Vendor content marketing | Not cited as evidence. May be logged as a conflicting signal. |

Every external figure carries its publication name and date into the brief. Anything that
cannot be attributed is dropped rather than softened.

---

## Research log

| Stage | # | Query | Run date | Outcome | Notes |
|---|---|---|---|---|---|
| 1 | Q1 | Competitive landscape, cause | | | |
| 1 | Q2 | Licensing and enterprise adoption | | | |
| 2 | | Written after insights are drafted | | | |

Outcome is one of: confirmed, complicated, contradicted. "Complicated" is the most
valuable and the one most often left unrecorded.
