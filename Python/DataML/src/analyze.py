"""
Sales Data Analysis Script
Usage: python src/analyze.py [--data data/sales_data.csv] [--plots plots/]
"""

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).parent.parent
PLOTS_DIR = ROOT / "plots"
DATA_PATH = ROOT / "data" / "sales_data.csv"


def load_and_clean(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} rows, {df.shape[1]} columns")

    missing = df.isnull().sum()
    if missing.any():
        print(f"\nMissing values:\n{missing[missing > 0]}")

    df["date"] = pd.to_datetime(df["date"])
    df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
    df["sales"].fillna(df["units"] * df["price"] * (1 - df["discount"]), inplace=True)
    df["month"] = df["date"].dt.to_period("M")
    df["month_num"] = df["date"].dt.month

    print(f"\nAfter cleaning: {df.isnull().sum().sum()} missing values remaining")
    return df


def print_stats(df: pd.DataFrame):
    print("\n" + "=" * 50)
    print("BASIC STATISTICS")
    print("=" * 50)
    numeric = df[["sales", "units", "price", "discount", "customer_age", "rating"]]
    stats = numeric.agg(["mean", "median", "min", "max", "std"]).round(2)
    print(stats.to_string())

    print("\n--- Sales by Region ---")
    region_stats = df.groupby("region")["sales"].agg(["sum", "mean", "count"]).round(2)
    region_stats.columns = ["Total Sales", "Avg Sale", "Transactions"]
    print(region_stats.to_string())

    print("\n--- Sales by Product ---")
    product_stats = df.groupby("product")["sales"].agg(["sum", "mean", "count"]).round(2)
    product_stats.columns = ["Total Sales", "Avg Sale", "Transactions"]
    print(product_stats.sort_values("Total Sales", ascending=False).to_string())

    total = df["sales"].sum()
    print(f"\nTotal Revenue: ${total:,.2f}")
    best_month = df.groupby("month")["sales"].sum().idxmax()
    print(f"Best Month:    {best_month}")


def plot_monthly_trend(df: pd.DataFrame, out: Path):
    monthly = df.groupby("month_num")["sales"].sum().reset_index()
    monthly.columns = ["month", "total_sales"]

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(monthly["month"], monthly["total_sales"], marker="o", linewidth=2.5,
            color="#4f6ef7", markersize=8)
    ax.fill_between(monthly["month"], monthly["total_sales"], alpha=0.15, color="#4f6ef7")

    z = np.polyfit(monthly["month"], monthly["total_sales"], 1)
    p = np.poly1d(z)
    ax.plot(monthly["month"], p(monthly["month"]), "--", color="#f97316",
            linewidth=1.5, label="Trend")

    ax.set_title("Monthly Revenue Trend (2023)", fontsize=15, fontweight="bold", pad=15)
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales ($)")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan","Feb","Mar","Apr","May","Jun",
                        "Jul","Aug","Sep","Oct","Nov","Dec"])
    ax.legend()
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    path = out / "monthly_trend.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved: {path}")


def plot_sales_by_region(df: pd.DataFrame, out: Path):
    region_product = df.groupby(["region", "product"])["sales"].sum().unstack(fill_value=0)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    region_total = df.groupby("region")["sales"].sum().sort_values(ascending=False)
    colors = sns.color_palette("Blues_d", len(region_total))
    axes[0].bar(region_total.index, region_total.values, color=colors)
    axes[0].set_title("Total Sales by Region", fontsize=13, fontweight="bold")
    axes[0].set_ylabel("Total Sales ($)")
    axes[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    axes[0].grid(axis="y", alpha=0.3)

    region_product.plot(kind="bar", ax=axes[1], colormap="tab10", edgecolor="white", linewidth=0.5)
    axes[1].set_title("Sales by Region & Product", fontsize=13, fontweight="bold")
    axes[1].set_ylabel("Sales ($)")
    axes[1].set_xlabel("")
    axes[1].tick_params(axis="x", rotation=0)
    axes[1].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    axes[1].legend(title="Product", bbox_to_anchor=(1.01, 1), loc="upper left")
    axes[1].grid(axis="y", alpha=0.3)

    plt.tight_layout()
    path = out / "sales_by_region.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")


def plot_rating_vs_sales(df: pd.DataFrame, out: Path):
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    products = df["product"].unique()
    palette = dict(zip(products, sns.color_palette("tab10", len(products))))
    for product, group in df.groupby("product"):
        axes[0].scatter(group["rating"], group["sales"],
                        label=product, alpha=0.7, s=60, color=palette[product])
    axes[0].set_title("Rating vs Sales", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Customer Rating")
    axes[0].set_ylabel("Sales ($)")
    axes[0].legend(title="Product")
    axes[0].grid(alpha=0.3)

    axes[1].hist(df["customer_age"], bins=15, color="#4f6ef7", edgecolor="white", linewidth=0.8)
    axes[1].set_title("Customer Age Distribution", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Age")
    axes[1].set_ylabel("Count")
    axes[1].grid(axis="y", alpha=0.3)

    plt.tight_layout()
    path = out / "rating_vs_sales.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved: {path}")


def main():
    parser = argparse.ArgumentParser(description="Sales data analysis")
    parser.add_argument("--data", type=Path, default=DATA_PATH)
    parser.add_argument("--plots", type=Path, default=PLOTS_DIR)
    args = parser.parse_args()

    if not args.data.exists():
        print(f"ERROR: File not found: {args.data}", file=sys.stderr)
        sys.exit(1)

    args.plots.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", font_scale=1.05)

    df = load_and_clean(args.data)
    print_stats(df)

    print("\nGenerating plots...")
    plot_monthly_trend(df, args.plots)
    plot_sales_by_region(df, args.plots)
    plot_rating_vs_sales(df, args.plots)

    print(f"\nDone. All plots saved to: {args.plots}/")


if __name__ == "__main__":
    main()
