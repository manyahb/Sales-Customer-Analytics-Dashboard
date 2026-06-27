# 📊 Sales & Customer Data Analytics Dashboard

> End-to-end data analysis project using **SQL**, **Python**, and **data visualization** to uncover revenue trends, customer segments, and product performance from retail sales data.

---

## 🗂️ Project Structure

```
sales-analytics/
├── sales_data.csv        # Retail sales dataset (orders, customers, products)
├── queries.sql           # SQL queries — joins, window functions, CTEs
├── analysis.py           # EDA pipeline — Pandas, Matplotlib, Seaborn, SciPy
├── model.py              # ML models — Scikit-learn (Linear Regression + Random Forest)
├── excel_summary.xlsx    # Formatted Excel workbook — KPIs, pivot tables, segmentation
├── tableau_guide.md      # Step-by-step Tableau dashboard recreation guide
├── dashboard.png         # Monthly revenue & profit dashboard output
├── segment_heatmap.png   # Revenue heatmap by segment × category
├── top_products.png      # Top products revenue vs profit chart
├── ml_evaluation.png     # ML model evaluation — Actual vs Predicted + Feature Importance
└── README.md
```

---

## 🎯 Objective

Analyze retail sales data to:
- Track **monthly revenue and profit trends**
- Identify **top-performing products and regions**
- Segment customers by **spend and behavior**
- Quantify the **impact of discounts on profit margins**
- Communicate findings through **interactive dashboards and charts**

---

## 🛠️ Tech Stack

| Tool | Usage |
|---|---|
| **Python** | Core analysis and ML pipeline |
| **Pandas / NumPy** | Data cleaning, aggregation, feature engineering |
| **Matplotlib / Seaborn** | Data visualization and dashboards |
| **SciPy** | Statistical tests (Pearson correlation, ANOVA) |
| **Scikit-learn** | ML models — Linear Regression, Random Forest, Cross-validation |
| **SQL** | Data extraction, joins, window functions, CTEs |
| **Microsoft Excel** | KPI dashboard, pivot tables, customer segmentation (4 sheets) |
| **Tableau** | Interactive dashboard — trend, category, region, scatter views |
| **Statistical Analysis** | Hypothesis testing, regression, correlation, segmentation |

---

## 📌 Key Analyses

### 1. KPI Summary
- Total Revenue, Profit, Orders, Avg Order Value, Profit Margin

### 2. Monthly Trend Analysis
- Revenue and profit tracked month-over-month
- MoM growth calculated using SQL window functions (`LAG`)

### 3. Product & Category Analysis
- Top 7 products ranked by revenue and profit
- Revenue breakdown across Electronics, Furniture, Office Supplies

### 4. Regional Performance
- Revenue and unique customers per region (North / South / East / West)

### 5. Customer Segmentation
- RFM-style segmentation: High-Value vs Standard customers (P75 threshold)
- Revenue heatmap: Segment × Product Category

### 6. ML — Profit Margin Prediction (`model.py`)
- **Linear Regression** and **Random Forest Regressor** trained on 8 features
- Cross-validation (5-fold) for robust evaluation
- Random Forest achieves R² = **0.976** | CV R² = **0.968**
- Feature importance: Product Category and Unit Price are top drivers

### 7. Statistical Analysis
- **Pearson Correlation**: Discount vs Profit Margin
- **One-Way ANOVA**: Profit differences across customer segments
- **Linear Regression**: Visualized discount impact trend

---

## 📊 Sample Outputs

### Dashboard — Monthly Revenue & Profit
![Dashboard](dashboard.png)

### Segment × Category Revenue Heatmap
![Heatmap](segment_heatmap.png)

### Top Products
![Top Products](top_products.png)

### ML Model Evaluation
![ML Evaluation](ml_evaluation.png)

---

## ▶️ How to Run

```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn scipy

# Run analysis
python analysis.py
```

---

## 💡 Key Findings

- **Electronics** is the highest-revenue category, contributing ~55% of total sales
- **Higher discounts (>15%)** show a statistically significant negative correlation with profit margins
- **Corporate segment** generates the highest average order value
- **West region** leads in total revenue; **South** has the highest customer count

---

## 👩‍💻 Author

**Manya H B** — CSE, RV Institute of Technology and Management, Bengaluru  
📧 manyahb6@gmail.com | [GitHub](https://github.com/manyahb) | [LinkedIn](https://www.linkedin.com/in/manya-hb)
