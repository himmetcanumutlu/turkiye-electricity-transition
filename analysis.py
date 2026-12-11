"""Türkiye electricity mix 2015-2025: source shares and the hydro-gas relationship.

Data: Ember (2026), via Our World in Data. Run: python analysis.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "turkiye_electricity_by_source_2015_2025.csv"
FIG = ROOT / "figures"
SOURCE_NOTE = "Source: Ember (2026), via Our World in Data; author's calculations."


def load() -> pd.DataFrame:
    d = pd.read_csv(DATA).set_index("year")
    d["total_twh"] = d.sum(axis=1)
    groups = {
        "Coal": d.coal_twh,
        "Gas": d.gas_twh,
        "Hydro": d.hydro_twh,
        "Wind + Solar": d.wind_twh + d.solar_twh,
        "Geothermal + Bioenergy": d.other_renewables_twh + d.bioenergy_twh,
        "Oil": d.oil_twh,
    }
    g = pd.DataFrame(groups)
    g["Total"] = d.total_twh
    return g


def summary_table(g: pd.DataFrame) -> pd.DataFrame:
    shares = g.div(g.Total, axis=0) * 100
    t = pd.DataFrame({
        "2015 (TWh)": g.loc[2015], "2015 share (%)": shares.loc[2015],
        "2025 (TWh)": g.loc[2025], "2025 share (%)": shares.loc[2025],
        "Change (TWh)": g.loc[2025] - g.loc[2015],
    })
    return t.round(1)


def hydro_gas(g: pd.DataFrame):
    dd = g.diff().dropna()
    r_gas = np.corrcoef(dd.Hydro, dd.Gas)[0, 1]
    r_coal = np.corrcoef(dd.Hydro, dd.Coal)[0, 1]
    slope, intercept = np.polyfit(dd.Hydro, dd.Gas, 1)
    return dd, r_gas, r_coal, slope, intercept


def fig_shares(g: pd.DataFrame) -> None:
    shares = g.div(g.Total, axis=0) * 100
    colors = {"Coal": "#4a4a4a", "Gas": "#d9822b", "Hydro": "#2b6cb0",
              "Wind + Solar": "#2f9e44", "Geothermal + Bioenergy": "#a0a0a0"}
    offsets = {"Gas": 6, "Wind + Solar": -6}
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=200)
    for name, c in colors.items():
        v = shares[name]
        ax.plot(v.index, v.values, marker="o", ms=3.5, lw=2, color=c, label=name)
        ax.annotate(f"{v.iloc[-1]:.1f}%", (v.index[-1], v.iloc[-1]), xytext=(5, offsets.get(name, 0)),
                    textcoords="offset points", va="center", fontsize=8, color=c)
    ax.set_xticks(range(2015, 2026)); ax.set_xlim(2014.6, 2025.9); ax.set_ylim(0, 42)
    ax.set_ylabel("Share of total generation (%)")
    ax.grid(axis="y", alpha=.3); ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=8, ncol=3, loc="upper center", bbox_to_anchor=(.5, -.1), frameon=False)
    ax.set_title("Figure 1. Türkiye electricity generation by source, 2015–2025 (% share)", fontsize=10, loc="left")
    fig.text(0.01, 0.005, SOURCE_NOTE, fontsize=7, color="#555")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(FIG / "fig1_generation_shares.png"); plt.close(fig)


def fig_hydro_gas(dd, r_gas, slope, intercept) -> None:
    fig, ax = plt.subplots(figsize=(6.5, 4.2), dpi=200)
    ax.axhline(0, color="#bbb", lw=.8); ax.axvline(0, color="#bbb", lw=.8)
    ax.scatter(dd.Hydro, dd.Gas, color="#2b6cb0", s=30, zorder=3)
    for year, row in dd.iterrows():
        ax.annotate(str(year), (row.Hydro, row.Gas), xytext=(4, 3), textcoords="offset points", fontsize=7.5)
    xs = np.linspace(dd.Hydro.min() - 3, dd.Hydro.max() + 3, 10)
    ax.plot(xs, slope * xs + intercept, "--", color="#d9822b", lw=1.3, label=f"Linear fit (r = {r_gas:.2f})")
    ax.set_xlabel("Year-on-year change in hydro generation (TWh)")
    ax.set_ylabel("Year-on-year change in gas generation (TWh)")
    ax.legend(fontsize=8, frameon=False); ax.grid(alpha=.25); ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("Figure 2. Annual change in hydro vs gas generation, 2016–2025 (TWh)", fontsize=9.5, loc="left")
    fig.text(0.01, 0.005, SOURCE_NOTE, fontsize=7, color="#555")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(FIG / "fig2_hydro_vs_gas.png"); plt.close(fig)


def main() -> None:
    FIG.mkdir(exist_ok=True)
    g = load()
    print("Table 1. Generation by source, 2015 vs 2025\n")
    print(summary_table(g).to_string(), "\n")
    dd, r_gas, r_coal, slope, intercept = hydro_gas(g)
    print(f"Correlation of yearly changes, hydro vs gas:  r = {r_gas:.2f}")
    print(f"Correlation of yearly changes, hydro vs coal: r = {r_coal:.2f}")
    print(f"Regression slope (gas on hydro): {slope:.2f} TWh per TWh")
    fig_shares(g)
    fig_hydro_gas(dd, r_gas, slope, intercept)
    print(f"\nFigures saved to {FIG}/")


if __name__ == "__main__":
    main()
