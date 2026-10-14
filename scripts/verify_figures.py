"""
Reproduce every headline figure in the Market Intelligence Brief from source.

The brief was produced by an AI agent. AI-generated figures are only as good as
their verification, so this script recomputes each one from the raw Kaggle extract
and checks it against the value stated in the brief.

Usage:
    pip install pandas matplotlib
    python scripts/verify_figures.py            # verify all figures
    python scripts/verify_figures.py --chart    # also redraw Figure 1
"""

from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "hf_models_snapshot_monthly.csv"

META = ["meta-llama", "facebook", "FacebookAI"]          # one company, three Hub accounts
EMBEDDING = ["sentence-similarity", "feature-extraction"]
TOL = 0.15                                               # tolerance for rounded values

results = []


def check(label, actual, stated, tol=TOL):
    ok = abs(actual - stated) <= tol
    results.append(ok)
    print(f"  {'PASS' if ok else 'FAIL'}  {label:<52} computed {actual:>9.2f}   brief {stated:>9.2f}")


def growth(series):
    return 100 * (series.iloc[-1] / series.iloc[0] - 1)


def main():
    df = pd.read_csv(DATA, low_memory=False)
    by_snap = df.groupby("snapshot_date").downloads.sum()
    first, last = by_snap.index[0], by_snap.index[-1]
    latest = df[df.snapshot_date == last]

    def org(names):
        names = [names] if isinstance(names, str) else names
        return df[df.author.isin(names)].groupby("snapshot_date").downloads.sum()

    print(f"\nSource: {DATA.name}  |  {len(df):,} rows  |  {df.snapshot_date.nunique()} snapshots  "
          f"|  {first} to {last}\n")

    print("Dataset shape")
    check("Distinct models", df.id.nunique(), 2140, 0)
    check("Distinct organisations", df.author.nunique(), 673, 0)

    print("\nMarket baseline (guardrail 6)")
    check("Total 30-day downloads, Feb (billions)", by_snap.iloc[0] / 1e9, 1.769, 0.001)
    check("Total 30-day downloads, Sep (billions)", by_snap.iloc[-1] / 1e9, 2.369, 0.001)
    check("Market growth, Feb to Sep (%)", growth(by_snap), 33.9)

    print("\nOrganisation growth vs baseline")
    for name, stated in [("Qwen", 60.0), ("google", 62.7), ("BAAI", 257.7), ("deepseek-ai", 49.3),
                         ("meta-llama", 5.6), ("facebook", -17.1), ("FacebookAI", -40.4),
                         ("mistralai", -21.0)]:
        check(f"{name} growth (%)", growth(org(name)), stated)
    check("Meta combined growth (%)", growth(org(META)), -23.5)
    check("Meta combined share, Sep (%)", 100 * org(META).iloc[-1] / by_snap.iloc[-1], 4.6)
    check("Qwen share of total, Sep (%)", 100 * org("Qwen").iloc[-1] / by_snap.iloc[-1], 12.3)

    print("\nSegments")
    tg = df[df.pipeline_tag == "text-generation"]
    tg_snap = tg.groupby("snapshot_date").downloads.sum()
    check("Text-generation share of total, Sep (%)", 100 * tg_snap.iloc[-1] / by_snap.iloc[-1], 16.7)
    tg_last = tg[tg.snapshot_date == last].groupby("author").downloads.sum()
    check("Qwen share of text-generation, Sep (%)", 100 * tg_last.get("Qwen", 0) / tg_last.sum(), 36.9)

    emb = df[df.pipeline_tag.isin(EMBEDDING)]
    emb_snap = emb.groupby("snapshot_date").downloads.sum()
    check("Embedding share of total, Sep (%)", 100 * emb_snap.iloc[-1] / by_snap.iloc[-1], 25.9)
    emb_last = emb[emb.snapshot_date == last].groupby("author").downloads.sum().sort_values(ascending=False)
    check("Embedding top-2 share, Sep (%)", 100 * emb_last.head(2).sum() / emb_last.sum(), 78.5)

    print("\nFigure 1: text-generation top-3 concentration")
    stated = [60.4, 59.6, 58.5, 57.7, 56.9, 51.9, 48.0, 48.4]
    series = []
    for (snap, g), s in zip(tg.groupby("snapshot_date"), stated):
        t = g.groupby("author").downloads.sum().sort_values(ascending=False)
        v = 100 * t.head(3).sum() / t.sum()
        series.append(v)
        check(f"Top-3 share {snap}", v, s, 0.05)

    print("\nGating (internal) and data-quality facts")
    gated = latest[latest.gated.astype(str) == "manual"].author.value_counts()
    check("meta-llama manual-gated models", gated.get("meta-llama", 0), 11, 0)
    check("google manual-gated models", gated.get("google", 0), 7, 0)
    check("license column populated rows", df.license.notna().sum(), 0, 0)
    check("pipeline_tag 'unknown', Sep (%)", 100 * (latest.pipeline_tag == "unknown").mean(), 11.9)

    passed = sum(results)
    print(f"\n{passed}/{len(results)} figures reproduced from source.\n")

    if "--chart" in sys.argv:
        draw_chart([pd.to_datetime(s).strftime("%b") for s in tg_snap.index], series)

    sys.exit(0 if passed == len(results) else 1)


def draw_chart(months, values):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(11, 5.4), dpi=150)
    ax.plot(months, values, marker="o", linewidth=2.6, color="#1F3864")
    for i, v in enumerate(values):
        ax.annotate(f"{v:.1f}%", (i, v), textcoords="offset points", xytext=(0, 10),
                    ha="center", fontsize=9.5, color="#1F3864", fontweight="bold")
    ax.set_ylim(40, 66)
    ax.set_ylabel("Top-3 share of text-generation downloads (%)")
    ax.set_title("Text-Generation: Top-3 Publisher Concentration (Feb - Sep 2026)",
                 fontweight="bold", color="#1F3864")
    ax.grid(axis="y", alpha=0.25, linestyle="--")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    out = ROOT / "assets" / "charts" / "fig1_concentration.png"
    plt.tight_layout()
    plt.savefig(out, facecolor="white")
    print(f"Figure 1 written to {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
