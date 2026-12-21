import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score, mean_absolute_percentage_error

# ==========================================
# 1. LOAD DATA & CHRONOLOGICAL SPLIT
# ==========================================
# FIX: Added 'sample_data/' to the file paths
us_df = pd.read_csv("sample_data/us_clean_shifted.csv", index_col=0, parse_dates=True)
oh_df = pd.read_csv("sample_data/ohio_clean_shifted.csv", index_col=0, parse_dates=True)

# Split at 2023-01-01
split_date = '2023-01-01'
us_train = us_df[us_df.index < split_date]
us_test = us_df[us_df.index >= split_date]
oh_train = oh_df[oh_df.index < split_date]
oh_test = oh_df[oh_df.index >= split_date]

target = 'ILI_UNWEIGHTED'
predictors = [col for col in us_df.columns if col != target]

X_train, y_train = us_train[predictors], us_train[target]
X_test, y_test = us_test[predictors], us_test[target]

# ==========================================
# 2. TRAIN MODEL (Same params as before)
# ==========================================
model = RandomForestRegressor(n_estimators=100, max_depth=5, min_samples_split=10, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# ==========================================
# 3. ADVANCED METRICS
# ==========================================
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)
mape = mean_absolute_percentage_error(y_test, y_pred) * 100 # Expressed as %

print("=== US COMBINED MODEL: ADVANCED METRICS ===")
print(f"MAE:  {mae:.4f} (Locked in paper)")
print(f"RMSE: {rmse:.4f} (Locked in paper)")
print(f"R² Score: {r2:.4f} (Higher is better, max 1.0)")
print(f"MAPE: {mape:.2f}% (Average % error - great for hospital admins)")

# ==========================================
# 4. GRAPH 1: FEATURE IMPORTANCE (The "Why")
# ==========================================
importances = pd.Series(model.feature_importances_, index=predictors).sort_values(ascending=True)

plt.figure(figsize=(10, 6))
importances.plot(kind='barh', color='#2F4F4F') # Dark Slate Gray for minimalist vibe
plt.title('Feature Importance: US Combined ILI Model', fontsize=14, fontweight='bold')
plt.xlabel('Relative Importance Score')
plt.tight_layout()
plt.savefig('graph_feature_importance.png', dpi=300)
plt.show()

# ==========================================
# 5. GRAPH 2: ACTUAL vs PREDICTED + RESIDUALS
# ==========================================
residuals = y_test - y_pred

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Top: Actual vs Predicted
ax1.plot(y_test.index, y_test, label='Actual ILI', color='#2F4F4F', linewidth=2)
ax1.plot(y_test.index, y_pred, label='Predicted ILI', color='#B22222', linestyle='--', linewidth=2)
ax1.set_title('US Test Set (2023-2026): Actual vs Predicted ILI', fontsize=14, fontweight='bold')
ax1.legend()
ax1.set_ylabel('ILI Percentage')

# Bottom: Residuals (Error over time)
ax2.bar(residuals.index, residuals, color='#708090', alpha=0.7)
ax2.axhline(y=0, color='black', linewidth=1)
ax2.set_title('Residuals (Prediction Error) Over Time', fontsize=14, fontweight='bold')
ax2.set_ylabel('Error (Actual - Predicted)')
ax2.set_xlabel('Date')

plt.tight_layout()
plt.savefig('graph_actual_vs_predicted_residuals.png', dpi=300)
plt.show()

# ==========================================
# 6. GRAPH 3: CORRELATION HEATMAP (Multicollinearity Check)
# ==========================================
corr_matrix = us_df[predictors + [target]].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Feature Correlation Heatmap', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('graph_correlation_heatmap.png', dpi=300)
plt.show()

# ==========================================
# 7. UNCERTAINTY QUANTIFICATION (Prediction Intervals)
# ==========================================
# Get predictions from every single tree in the forest
tree_preds = np.array([tree.predict(X_test) for tree in model.estimators_])
pred_std = np.std(tree_preds, axis=0)
pred_mean = np.mean(tree_preds, axis=0)

# 95% Confidence Interval (approx mean +/- 1.96 * std)
lower_bound = pred_mean - 1.96 * pred_std
upper_bound = pred_mean + 1.96 * pred_std

print("\n=== UNCERTAINTY QUANTIFICATION (First 5 weeks of Test Set) ===")
for i in range(5):
    print(f"Week {y_test.index[i].date()}: Predicted {pred_mean[i]:.2f}% | 95% CI: [{lower_bound[i]:.2f}%, {upper_bound[i]:.2f}%]")
