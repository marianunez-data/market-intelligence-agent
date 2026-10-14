# Market Intelligence Agent: Open-Weight AI Model Adoption

An agentic AI workflow built in **Amazon Quick Suite** that turns 8,000 rows of Hugging Face adoption data and two external research runs into a decision-grade intelligence brief, with every figure independently verified against source.

**The decision it supports:** which open-weight model families should an enterprise AI platform support natively in its 2027 roadmap?

![Figure 1](assets/charts/fig1_concentration.png)

---

## What this project demonstrates

| Skill | Evidence in this repo |
|---|---|
| **Agent design** | A custom agent with 9 data-specific guardrails and 5 response modes, each guardrail derived from profiling the source data before any analysis ran. [`agent/`](agent/) |
| **Prompt engineering as versioned engineering** | Instructions shipped as v1 (research) and v2 (synthesis), with a changelog where every change cites the observed failure that caused it. |
| **Adversarial testing of an LLM agent** | Six guardrail tests run before any paid research budget was spent. All passed. [`verification/agent_verification.md`](verification/agent_verification.md) |
| **Evaluating AI output, not trusting it** | Both research reports audited twice: once by the AI itself, once independently against source data. [`verification/research_validation.md`](verification/research_validation.md) |
| **Reproducibility** | One script recomputes all 32 headline figures from the raw CSV. **32 of 32 match.** [`scripts/verify_figures.py`](scripts/verify_figures.py) |
| **Executive communication** | A leadership brief with a one-page decision dashboard, confidence ratings and an impact vs effort matrix. [`deliverables/`](deliverables/) |

---

## Headline findings

| # | Insight | Key figure | Confidence |
|---|---|---|---|
| 1 | Qwen is the dominant publisher and a baseline requirement | +60.0% growth vs a +33.9% market baseline; 36.9% of text-generation | High |
| 2 | Embedding is the largest segment and is consolidating | 25.9% of downloads; two publishers hold 78.5% | Medium-High |
| 3 | Google Gemma has the strongest corroborated enterprise signal | +62.7% downloads, independently matched by an enterprise survey | High |
| 4 | Meta is declining, but dropping Llama would be premature | Combined -23.5%, attributed to a strategic pivot; 35% enterprise deployment retained | High / Medium |
| 5 | Text-generation is fragmenting | Top-3 concentration fell from 60.4% to 48.4% | Medium-High |

Full analysis: [`deliverables/Market_Intelligence_Brief.pdf`](deliverables/Market_Intelligence_Brief.pdf)

---

## The most interesting result: where AI self-assessment fails

Each Quick Research report was asked to grade the reliability of its own claims. The same claims were then checked independently against the data.

| Capability | Run 1 | Run 2 | Verdict |
|---|---|---|---|
| Methodological criticism | Strong | Stronger | Reliable |
| Source bias detection | Partial | Strong | Improved with better prompts |
| Conflict identification | Weak | Strong | Improved with better prompts |
| Rating calibration | Optimistic | Calibrated | Improved with better prompts |
| **Provenance classification** | **Failed** | **Failed identically** | **Systematic** |
| **Verification against data** | **Absent** | **Absent** | **Structural** |

In both runs the system classified documents **it had generated itself** as primary external sources, rated at the highest credibility tier. In the second run it cited the first run as external evidence. Neither run caught four incorrect model counts, because it cannot recompute a figure from source.

**Better prompting fixed four of six weaknesses. The other two did not move.** Self-assessment is a useful layer, and it is not a substitute for verification against data.

---

## Architecture

```mermaid
flowchart LR
    K[Kaggle: Hugging Face Hub<br/>adoption data, Apache 2.0] -->|profile, month-end filter| S[(Quick Suite Space<br/>8,000 rows + provenance)]
    S --> A[Chat Agent<br/>9 guardrails, 5 modes]
    Q[Quick Research<br/>2 queries, plans revised 4x each] --> S
    A -->|guardrail tests| V1{Verification<br/>6/6 passed}
    Q -->|self-audit + independent audit| V2{Research validation}
    V1 --> M[Market Analysis]
    V2 --> M
    M --> R[Reliability Evaluation]
    R --> B[Market Intelligence Brief]
    B --> X[scripts/verify_figures.py<br/>32/32 reproduced]
```

**Internal data measures what is being adopted. External research explains why.** The two are kept strictly separate, and every figure in every deliverable is labelled INTERNAL or EXTERNAL.

---

## Why the guardrails matter

Each guardrail blocks a specific error this dataset makes possible. Three examples:

- **The downloads field is a 30-day rolling count.** Summing it across months would inflate totals roughly thirtyfold. The agent refuses, and was tested on exactly this.
- **The `license` column is empty in all 8,000 rows.** An unguarded agent invents licence percentages. This one states the gap and routes the question to external research.
- **Cumulative vs 30-day figures are not comparable.** Asked whether its data confirmed an external claim of "600 million Meta downloads," the agent explained the mismatch, then noticed unprompted that Meta publishes under three Hub accounts and combined them. That grouping was adopted for the rest of the project.

![Guardrail test](assets/screenshots/02_guardrail_test_stock_vs_flow.png)

---

## Reproduce the numbers

Download or clone this repository, then from its root folder:

```bash
pip install -r requirements.txt
python scripts/verify_figures.py --chart
```

Expected output ends with:

```
32/32 figures reproduced from source.
```

---

## A correction worth showing

The market baseline was first computed as +45.2% from the daily source file. The file uploaded to the agent was the month-end extract, which gives **+33.9%**. Independent verification caught the mismatch, and it was fixed in agent instructions v2 before any analysis ran. Early screenshots still show the old figure, deliberately left as a faithful log.

---

## Repository map

```
agent/           Agent instructions v1 (research) and v2 (synthesis), with changelog
data/            Month-end extract used by the agent, two rollups, provenance note
research/        Research plan and both Quick Research outputs
verification/    Agent guardrail tests and the two-way research audit
deliverables/    Market Intelligence Brief, Reliability Evaluation, Development Report
scripts/         verify_figures.py: recompute every headline figure from source
assets/          Charts and Quick Suite screenshots
```

---

## Tools

Amazon Quick Suite (Spaces, Chat Agents, Quick Chat, Quick Research) · Python · pandas · matplotlib

## Limitations

- Data covers the **top 1,000 models by download**, not the full Hub of roughly two million repositories.
- Downloads measure adoption volume, not revenue, quality or enterprise value.
- Seven-month window. Trends may be cyclical rather than structural.
- Hugging Face cannot observe cloud marketplace or proprietary inference distribution.

## Data and licence

Source data from the Hugging Face public Hub API, published on Kaggle under **Apache 2.0**. The file in `data/` is filtered to eight month-end snapshots; all 13 original columns are retained and no values were modified. See [`data/PROVENANCE.md`](data/PROVENANCE.md).

Built as part of the AWS Agentic AI Nanodegree (Udacity).

**Author:** Maria Camila Gonzalez Nuñez · [LinkedIn](https://www.linkedin.com/in/marianunez-data)
