# 📈 Indirect ILI Forecasting System

An engineering research project evaluating whether indirect Google Trends search signals can improve machine learning forecasts of Influenza-Like Illness (ILI) in the United States and Ohio.

## 🎯 Objective
To design a low-cost, reproducible forecasting pipeline that predicts next-week ILI activity for hospital resource allocation, comparing traditional CDC ILINet data against indirect behavioral search signals.

## 🔑 Key Findings
- **ML Outperforms Baselines**: Random Forest models reduced prediction error by 76% compared to simple baselines (US MAE: 0.4061).
- **The "Noise" Discovery**: Adding indirect Google Trends signals *degraded* accuracy at the state level due to sparse data and multicollinearity (0.88 correlation between symptom searches).
- **Data Leakage Fix**: Implemented a strict 1-week predictor shift to ensure chronological validity and prevent the model from "seeing the future."

## 🛠️ Tech Stack
- **Language**: Python 3.x
- **Libraries**: `pandas` (data manipulation), `scikit-learn` (Random Forest regression), `matplotlib`/`seaborn` (visualization)
- **Data Sources**: CDC ILINet (weekly surveillance), Google Trends (historical search volume)

## 📂 Repository Structure
- `src/`: Python scripts for data preprocessing and model training.
- `data/`: Raw and processed CSV files (not included in this public repo).
- `README.md`: This project documentation.

## 🚀 How to Run
1. Clone the repository.
2. Install dependencies: `pip install pandas scikit-learn matplotlib seaborn`
3. Place your CSV files in the `data/` directory.
4. Run the preprocessing script: `python src/preprocessing.py`
5. Run the modeling script: `python src/modeling.py`

---
*Built by Luke Xie | 8th Grade Engineering Research*
