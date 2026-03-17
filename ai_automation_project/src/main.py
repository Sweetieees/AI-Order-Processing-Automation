from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import generate_ai_like_summary


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "orders.csv"
OUTPUT_PATH = BASE_DIR / "output" / "report.txt"


def load_and_clean_data(csv_path: Path) -> pd.DataFrame:
    """Load raw order data and apply simple cleaning rules."""
    df = pd.read_csv(csv_path)

    # Fill missing quantities with 1
    df["quantity"] = df["quantity"].fillna(1)

    # Fill missing prices with the average known price
    df["price"] = df["price"].fillna(df["price"].mean())

    # Keep only completed orders
    df = df[df["status"].str.lower() == "completed"].copy()

    # Create revenue column
    df["revenue"] = df["quantity"] * df["price"]

    return df


def compute_metrics(df: pd.DataFrame) -> dict:
    """Compute key reporting metrics from cleaned order data."""
    total_revenue = df["revenue"].sum()
    total_orders = df["order_id"].nunique()

    top_products = df.groupby("product")["quantity"].sum().sort_values(ascending=False)
    top_product = top_products.index[0]
    top_product_qty = float(top_products.iloc[0])

    avg_order_value = df.groupby("order_id")["revenue"].sum().mean()

    return {
        "total_revenue": float(total_revenue),
        "total_orders": int(total_orders),
        "top_product": str(top_product),
        "top_product_qty": float(top_product_qty),
        "avg_order_value": float(avg_order_value),
    }



def build_report(metrics: dict) -> str:
    """Build a text report combining raw metrics and AI-style insights."""
    ai_summary = generate_ai_like_summary(
        total_revenue=metrics["total_revenue"],
        total_orders=metrics["total_orders"],
        top_product=metrics["top_product"],
        top_product_qty=metrics["top_product_qty"],
        avg_order_value=metrics["avg_order_value"],
    )

    report = f"""DATA SUMMARY
============
Total Revenue: {metrics['total_revenue']:.2f}
Total Orders: {metrics['total_orders']}
Top Product: {metrics['top_product']} ({metrics['top_product_qty']:.0f} units)
Average Order Value: {metrics['avg_order_value']:.2f}

{ai_summary}
"""
    return report



def save_report(report_text: str, output_path: Path) -> None:
    """Save the generated report to disk."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report_text, encoding="utf-8")



def main() -> None:
    df = load_and_clean_data(DATA_PATH)
    metrics = compute_metrics(df)
    report = build_report(metrics)
    save_report(report, OUTPUT_PATH)

    print("Automation completed successfully.")
    print(f"Report saved to: {OUTPUT_PATH}")
    print()
    print(report)


if __name__ == "__main__":
    main()
