"""
Sales & Customer Data Analytics Dashboard — ML Modelling
Author: Manya H B | 1RF23CS091 | RV Institute of Technology and Management
Description: Predict profit margin using Scikit-learn (Linear Regression + Random Forest)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings("ignore")

# ── 1. LOAD & PREPARE DATA ───────────────────────────────────────────────────
df = pd.read_csv("sales_data.csv", parse_dates=["order_date"])
df["month"]         = df["order_date"].dt.month
df["quarter"]       = df["order_date"].dt.quarter
df["profit_margin"] = (df["profit"] / df["sales"] * 100).round(4)

print("=== Dataset ===")
print(f"Shape: {df.shape} | Target: profit_margin | Range: {df['profit_margin'].min():.2f}% – {df['profit_margin'].max():.2f}%")

# ── 2. FEATURE ENGINEERING ────────────────────────────────────────────────────
le = LabelEncoder()
for col in ["segment", "region", "product_category"]:
    df[f"{col}_enc"] = le.fit_transform(df[col])

features = ["unit_price", "quantity", "discount", "month", "quarter",
            "segment_enc", "region_enc", "product_category_enc"]
target   = "profit_margin"

X = df[features]
y = df[target]

# ── 3. TRAIN/TEST SPLIT ───────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"\nTrain: {len(X_train)} | Test: {len(X_test)}")

scaler  = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

# ── 4. LINEAR REGRESSION ─────────────────────────────────────────────────────
lr = LinearRegression()
lr.fit(X_train_sc, y_train)
y_pred_lr = lr.predict(X_test_sc)

cv_lr = cross_val_score(lr, scaler.transform(X), y, cv=5, scoring="r2")

print("\n=== Linear Regression ===")
print(f"  MAE  : {mean_absolute_error(y_test, y_pred_lr):.4f}")
print(f"  RMSE : {np.sqrt(mean_squared_error(y_test, y_pred_lr)):.4f}")
print(f"  R²   : {r2_score(y_test, y_pred_lr):.4f}")
print(f"  CV R²: {cv_lr.mean():.4f} ± {cv_lr.std():.4f}")

# Coefficients
coef_df = pd.DataFrame({"Feature": features, "Coefficient": lr.coef_}).sort_values("Coefficient")
print("\n  Feature Coefficients:")
print(coef_df.to_string(index=False))

# ── 5. RANDOM FOREST ─────────────────────────────────────────────────────────
rf = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=5)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

cv_rf = cross_val_score(rf, X, y, cv=5, scoring="r2")

print("\n=== Random Forest Regressor ===")
print(f"  MAE  : {mean_absolute_error(y_test, y_pred_rf):.4f}")
print(f"  RMSE : {np.sqrt(mean_squared_error(y_test, y_pred_rf)):.4f}")
print(f"  R²   : {r2_score(y_test, y_pred_rf):.4f}")
print(f"  CV R²: {cv_rf.mean():.4f} ± {cv_rf.std():.4f}")

# Feature importance
fi_df = pd.DataFrame({"Feature": features, "Importance": rf.feature_importances_}).sort_values("Importance", ascending=False)
print("\n  Feature Importances:")
print(fi_df.to_string(index=False))

# ── 6. VISUALIZATIONS ────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
fig.suptitle("ML Model Evaluation — Profit Margin Prediction", fontsize=13, fontweight="bold")

# Actual vs Predicted — LR
axes[0].scatter(y_test, y_pred_lr, alpha=0.7, color="#4C72B0", edgecolors="white", s=60)
lims = [min(y_test.min(), y_pred_lr.min()), max(y_test.max(), y_pred_lr.max())]
axes[0].plot(lims, lims, "r--", linewidth=1.5)
axes[0].set_xlabel("Actual Profit Margin (%)")
axes[0].set_ylabel("Predicted")
axes[0].set_title(f"Linear Regression\nR² = {r2_score(y_test, y_pred_lr):.3f}")

# Actual vs Predicted — RF
axes[1].scatter(y_test, y_pred_rf, alpha=0.7, color="#55A868", edgecolors="white", s=60)
axes[1].plot(lims, lims, "r--", linewidth=1.5)
axes[1].set_xlabel("Actual Profit Margin (%)")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Random Forest\nR² = {r2_score(y_test, y_pred_rf):.3f}")

# Feature Importance — RF
axes[2].barh(fi_df["Feature"], fi_df["Importance"], color="#4C72B0", edgecolor="white")
axes[2].set_title("Feature Importance (RF)")
axes[2].set_xlabel("Importance")

plt.tight_layout()
plt.savefig("ml_evaluation.png", bbox_inches="tight")
plt.show()
print("\n✅ ML evaluation chart saved as ml_evaluation.png")

# ── 7. MODEL COMPARISON SUMMARY ──────────────────────────────────────────────
print("\n=== Model Comparison ===")
summary = pd.DataFrame({
    "Model"   : ["Linear Regression", "Random Forest"],
    "MAE"     : [mean_absolute_error(y_test, y_pred_lr), mean_absolute_error(y_test, y_pred_rf)],
    "RMSE"    : [np.sqrt(mean_squared_error(y_test, y_pred_lr)), np.sqrt(mean_squared_error(y_test, y_pred_rf))],
    "R²"      : [r2_score(y_test, y_pred_lr), r2_score(y_test, y_pred_rf)],
    "CV R² (mean)": [cv_lr.mean(), cv_rf.mean()]
})
print(summary.round(4).to_string(index=False))
best = summary.loc[summary["R²"].idxmax(), "Model"]
print(f"\n  ✅ Best Model: {best}")
