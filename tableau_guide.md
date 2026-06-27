# Tableau Dashboard — Step-by-Step Guide

> Since Tableau is a desktop/cloud tool, this file documents the dashboard design and how to recreate it using `sales_data.csv`. Screenshots from Tableau Public are included in the repo.

---

## 📁 Data Source

Connect Tableau to `sales_data.csv`:
- Open Tableau Public (free) → **Connect to Data** → **Text File** → select `sales_data.csv`
- Set `order_date` as **Date** data type

---

## 📊 Dashboard: 4 Views

### View 1 — Monthly Revenue Trend (Line Chart)
- **Rows**: `SUM(Sales)`
- **Columns**: `MONTH(Order Date)`
- **Mark**: Line
- **Color**: `SUM(Profit)` (gradient)
- **Title**: "Monthly Revenue Trend"

### View 2 — Revenue by Category (Bar Chart)
- **Rows**: `Product Category`
- **Columns**: `SUM(Sales)`
- **Sort**: Descending
- **Color**: Category (dimension)
- **Label**: On (show values)
- **Title**: "Revenue by Product Category"

### View 3 — Region Revenue Map (Filled Map or Pie)
- **Rows**: `Region`
- **Columns**: `SUM(Sales)`
- **Mark**: Pie or Bar
- **Color**: Region
- **Title**: "Revenue by Region"

### View 4 — Discount vs Profit Margin (Scatter Plot)
- **Rows**: `AVG(Profit Margin)` *(calculated field: `[Profit]/[Sales]*100`)*
- **Columns**: `AVG(Discount)`
- **Detail**: `Order ID`
- **Trend Line**: Linear (Add via Analytics pane)
- **Title**: "Discount Impact on Profit Margin"

---

## 🧮 Calculated Fields

| Field Name | Formula |
|---|---|
| Profit Margin % | `[Profit] / [Sales] * 100` |
| Customer Tier | `IF SUM([Sales]) >= 1713 THEN "High-Value" ELSE "Standard" END` |
| MoM Growth | Use Table Calculation → **Percent Difference** on Sales |

---

## 🎨 Dashboard Assembly

1. Create a new **Dashboard** → set size to **1200 × 800**
2. Drag all 4 views onto the canvas (2×2 grid layout)
3. Add a **text box** at top: "Sales & Customer Analytics Dashboard"
4. Add **filters**: Region, Segment, Product Category (show as dropdown)
5. Enable **filter actions**: clicking a bar filters all other views

---

## 🌐 Publish to Tableau Public

1. **File → Save to Tableau Public** (free account required)
2. Copy the public link and add it to your GitHub README

---

## 📌 Key Insights from the Dashboard

- **Electronics** drives ~55% of total revenue but has thinner margins on discounted items
- **Discount > 15%** shows a clear negative impact on profit margin (visible in scatter)
- **Corporate segment** has the highest average order value
- **West region** leads in revenue; **South** in customer volume

---

*Built with Tableau Public — [Tableau Public Profile Link]*
