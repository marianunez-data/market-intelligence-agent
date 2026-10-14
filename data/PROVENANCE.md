# Data Provenance and Preparation Note

**Space:** Market Intelligence Agent, Open-Weight AI Model Adoption
**Prepared:** 25 September 2026

---

## 1. Source dataset

| Field | Value |
|---|---|
| Dataset | Hugging face models trending |
| Platform | Kaggle |
| Upstream source | Hugging Face public Hub API |
| Update frequency | Daily |
| Coverage in file | 24 February 2026 to 24 September 2026 |
| Daily snapshots | 212 |
| License | Apache 2.0 |
| Downloaded | 25 September 2026 |

The Kaggle dataset publishes four files. `hf_models_snapshot.csv` was selected as the
source for this analysis: 212,000 rows, 13 columns, 78 MB.

Files not used and why:

- `hf_recent_models.csv` — 100% of download values are zero and 71% of task tags are
  unknown. It records newly published repositories before any adoption occurs.
- `hf_datasets_snapshot.csv` — covers datasets rather than models. Different market.
- `hf_models_trending.csv` — overlapping coverage, narrower author set.

---

## 2. What was uploaded to this Space

| File | Rows | Size | Type |
|---|---|---|---|
| `hf_models_snapshot_monthly_MCGN.csv` | 8,000 | 3.0 MB | Source rows, date-filtered |
| `HF_Author_Trend_MCGN.csv` | 2,635 | 98 KB | Derived rollup |
| `HF_Market_Monthly_MCGN.csv` | 3,695 | 198 KB | Derived rollup |

---

## 3. Primary file: what was changed

**Nothing except which rows are present.**

The source file was filtered to the eight month-end snapshot dates within the collection
window: 28 February, 31 March, 30 April, 31 May, 30 June, 31 July, 31 August and
24 September 2026.

- All 13 original columns retained, unrenamed
- No value computed, imputed, rounded or corrected
- No rows removed within a retained snapshot date
- Result: 2,140 distinct models across 673 organisations

The transformation is a single date filter and is fully reproducible from the Kaggle
download.

---

## 4. Why monthly rather than daily

Two reasons, in order of importance.

### 4.1 The download field is a rolling window

`downloads` is the **30-day rolling count** reported by the Hugging Face Hub, documented
as such in the dataset's own data card. It is a flow measure, not a cumulative total.

Consecutive daily rows therefore overlap by 29 of their 30 days. Retaining daily
granularity would invite any consuming system to sum 212 overlapping windows and report
a figure roughly thirty times the true value.

Monthly spacing removes that failure mode while preserving the trend. Eight points across
seven months is sufficient to measure direction and rate of change.

### 4.2 Platform constraint

The 78 MB source file exceeds the Space upload limit. Filtering was required regardless.

The filter was chosen on the analytical ground in 4.1, not on file size alone. Had size
been the only consideration, a random sample or a top-N author cut would have been
simpler, and both would have damaged the data. A date filter preserves complete
population coverage at each retained point in time.

---

## 5. Derived companion files

Both are computed from the same source file.

**`HF_Author_Trend_MCGN.csv`** — grouped by month and organisation. Columns:
`models_tracked`, `downloads_30d`, `likes_total`, `share_pct`.

**`HF_Market_Monthly_MCGN.csv`** — grouped by month, organisation and task category.
Same metrics plus `share_of_month_pct`.

Both use one month-end snapshot per month, for the reason in 4.1. Neither sums across
daily rows.

`models_tracked` is carried deliberately. It states how many models support each figure,
so a total resting on three models is not presented with the same weight as one resting
on a hundred.

**Purpose:** these files are a reliability measure. Pre-computing the totals removes the
need for the agent to perform arithmetic across 8,000 rows, which is the most common
origin of fabricated figures in generated analysis. The primary file remains available
for any question the rollups do not answer.

---

## 6. Scope boundaries that follow from the source

These constrain every conclusion drawn in this Space.

- **The file covers the top 1,000 models by download per day**, not the full Hub, which
  holds roughly two million model repositories. Findings describe the commercially
  relevant head of the market. Phrase every claim as "among the top 1,000 models by
  download."
- **The `license` column is empty in all 212,000 source rows.** No open-weight versus
  proprietary analysis is possible from this data.
- **`pipeline_tag` is "unknown" for 12.2% of rows.** Category shares understate every
  category by an unknown margin.
- **Downloads measure adoption, not revenue, quality or enterprise use.**
- **Top-1,000 membership changes over time.** An organisation's apparent growth may
  partly reflect more of its models entering the tracked set rather than rising demand.
  Share movements are directional evidence, not precise measurement.
- **30-day flow is not comparable to cumulative totals** reported by external sources.
  The two measure different things.

---

## 7. Attribution

Source data from the Hugging Face public Hub API, published on Kaggle under the Apache
2.0 license. Reproduced and filtered under the terms of that license, with the
modification described in section 3 stated as required.
