"""
Sales & Customer Data Analytics Dashboard
Author: Manya H B | 1RF23CS091 | RV Institute of Technology and Management
Description: End-to-end data analysis pipeline using Pandas, Matplotlib, and Seaborn
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings("ignore")

# ── Config ──────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({"figure.dpi": 150, "font.size": 10})

# ── 1. LOAD & CLEAN DATA ─────────────────────────────────────────────────────
df = pd.read_csv("sales_data.csv", parse_dates=["order_date"])

print("=== Dataset Overview ===")
print(df.shape)
print(df.dtypes)
print(df.isnull().sum())
print(df.describe())

# Feature engineering
df["month"]         = df["order_date"].dt.to_period("M")
df["month_label"]   = df["order_date"].dt.strftime("%b %Y")
df["profit_margin"] = (df["profit"] / df["sales"] * 100).round(2)

# ── 2. KPI SUMMARY ───────────────────────────────────────────────────────────
print("\n=== KPI Summary ===")
kpis = {
    "Total Orders"     : df["order_id"].nunique(),
    "Total Customers"  : df["customer_id"].nunique(),
    "Total Revenue"    : f"₹{df['sales'].sum():,.2f}",
    "Total Profit"     : f"₹{df['profit'].sum():,.2f}",
    "Avg Order Value"  : f"₹{df['sales'].mean():,.2f}",
    "Avg Profit Margin": f"{df['profit_margin'].mean():.2f}%",
}
for k, v in kpis.items():
    print(f"  {k:<22}: {v}")

# ── 3. STATISTICAL ANALYSIS ──────────────────────────────────────────────────
print("\n=== Statistical Analysis ===")

# Correlation: discount vs profit margin
corr, p_val = stats.pearsonr(df["discount"], df["profit_margin"])
print(f"  Discount vs Profit Margin — Pearson r: {corr:.3f}, p-value: {p_val:.4f}")
print(f"  Interpretation: {'Significant negative correlation' if corr < -0.3 and p_val < 0.05 else 'Weak/no significant correlation'}")

# One-way ANOVA: does profit differ across segments?
groups = [g["profit"].values for _, g in df.groupby("segment")]
f_stat, p_anova = stats.f_oneway(*groups)
print(f"\n  ANOVA (Profit ~ Segment) — F={f_stat:.3f}, p={p_anova:.4f}")
print(f"  Interpretation: {'Segments differ significantly in profit' if p_anova < 0.05 else 'No significant difference across segments'}")

# Revenue by category — descriptive stats
print("\n  Revenue by Category:")
print(df.groupby("product_category")["sales"].describe().round(2))

# ── 4. MONTHLY REVENUE TREND ─────────────────────────────────────────────────
monthly = (df.groupby("month_label")
             .agg(Revenue=("sales", "sum"), Profit=("profit", "sum"), Orders=("order_id", "count"))
             .reset_index())
# Sort chronologically
monthly["sort_key"] = pd.to_datetime(monthly["month_label"], format="%b %Y")
monthly = monthly.sort_values("sort_key")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Sales & Customer Data Analytics Dashboard", fontsize=14, fontweight="bold", y=1.01)

# Plot 1 — Monthly Revenue & Profit
ax = axes[0, 0]
x = range(len(monthly))
ax.bar(x, monthly["Revenue"], color="#4C72B0", alpha=0.8, label="Revenue")
ax.bar(x, monthly["Profit"],  color="#55A868", alpha=0.8, label="Profit")
ax.set_xticks(x)
ax.set_xticklabels(monthly["month_label"], rotation=45, ha="right")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"₹{v:,.0f}"))
ax.set_title("Monthly Revenue & Profit")
ax.legend()

# Plot 2 — Revenue by Category
ax = axes[0, 1]
cat_rev = df.groupby("product_category")["sales"].sum().sort_values(ascending=True)
bars = ax.barh(cat_rev.index, cat_rev.values, color=sns.color_palette("muted", len(cat_rev)))
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"₹{v:,.0f}"))
ax.set_title("Revenue by Product Category")
for bar, val in zip(bars, cat_rev.values):
    ax.text(val + 100, bar.get_y() + bar.get_height()/2, f"₹{val:,.0f}", va="center", fontsize=8)

# Plot 3 — Revenue by Region (pie)
ax = axes[1, 0]
reg_rev = df.groupby("region")["sales"].sum()
ax.pie(reg_rev, labels=reg_rev.index, autopct="%1.1f%%",
       colors=sns.color_palette("pastel", len(reg_rev)), startangle=90)
ax.set_title("Revenue by Region")

# Plot 4 — Discount vs Profit Margin (scatter + regression)
ax = axes[1, 1]
ax.scatter(df["discount"], df["profit_margin"], alpha=0.5, color="#4C72B0", edgecolors="white", s=50)
m, b, *_ = stats.linregress(df["discount"], df["profit_margin"])
x_line = np.linspace(df["discount"].min(), df["discount"].max(), 100)
ax.plot(x_line, m * x_line + b, color="red", linewidth=1.5, label=f"r = {corr:.2f}")
ax.set_xlabel("Discount (%)")
ax.set_ylabel("Profit Margin (%)")
ax.set_title("Discount vs Profit Margin")
ax.legend()

plt.tight_layout()
plt.savefig("dashboard.png", bbox_inches="tight")
plt.show()
print("\n✅ Dashboard saved as dashboard.png")

# ── 5. CUSTOMER SEGMENTATION ─────────────────────────────────────────────────
print("\n=== Customer Segmentation ===")
cust = df.groupby(["customer_id", "customer_name", "segment"]).agg(
    total_orders=("order_id", "count"),
    total_spent=("sales", "sum"),
    avg_order_value=("sales", "mean"),
    total_profit=("profit", "sum")
).reset_index()

p75 = cust["total_spent"].quantile(0.75)
cust["tier"] = cust["total_spent"].apply(lambda x: "High-Value" if x >= p75 else "Standard")

print(f"  High-Value customers (top 25% by spend): {(cust['tier']=='High-Value').sum()}")
print(f"  P75 spend threshold: ₹{p75:,.2f}")
print("\n  Top 5 customers:")
print(cust.nlargest(5, "total_spent")[["customer_name", "segment", "total_spent", "total_profit", "tier"]].to_string(index=False))

# Segment revenue heatmap
fig, ax = plt.subplots(figsize=(8, 4))
pivot = df.pivot_table(values="sales", index="segment", columns="product_category", aggfunc="sum").round(2)
sns.heatmap(pivot, annot=True, fmt=",.0f", cmap="Blues", linewidths=0.5, ax=ax)
ax.set_title("Revenue Heatmap: Segment × Product Category")
plt.tight_layout()
plt.savefig("segment_heatmap.png", bbox_inches="tight")
plt.show()
print("✅ Heatmap saved as segment_heatmap.png")

# ── 6. TOP PRODUCTS ───────────────────────────────────────────────────────────
top_products = (df.groupby("product_name")
                  .agg(Units_Sold=("quantity", "sum"),
                       Revenue=("sales", "sum"),
                       Profit=("profit", "sum"))
                  .sort_values("Revenue", ascending=False)
                  .head(7))

print("\n=== Top 7 Products by Revenue ===")
print(top_products.to_string())

fig, ax = plt.subplots(figsize=(9, 4))
top_products[["Revenue", "Profit"]].plot(kind="bar", ax=ax, color=["#4C72B0", "#55A868"], edgecolor="white")
ax.set_xticklabels(top_products.index, rotation=35, ha="right")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"₹{v:,.0f}"))
ax.set_title("Top Products — Revenue vs Profit")
ax.legend()
plt.tight_layout()
plt.savefig("top_products.png", bbox_inches="tight")
plt.show()
print("✅ Top products chart saved as top_products.png")
