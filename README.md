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
- `01_preprocessing.py`: Python script for data cleaning, alignment, and 1-week leakage prevention.
- `02_modeling.py`: Python script for Random Forest training, evaluation, and diagnostic visualization.
- `sample_data/`: Directory for raw CSV files (not included in this public repo).

## ⚠️ DATA REQUIREMENTS DISCLAIMER
This repository contains the *code* for the forecasting pipeline, but **not the raw data files** (to keep the repository lightweight and comply with data hosting best practices). 

To run this project locally, you must place your own CSV files in a folder named `sample_data/` with the following exact filenames:
1. `ILI_National.csv` (US CDC ILINet weekly data)
2. `cdc_ili_ohio.csv` (Ohio CDC ILINet weekly data, using % Unweighted ILI)
3. `GT_National.csv` (US Google Trends search volume for the 5 indirect terms)
4. `GT_Ohio.csv` (Ohio Google Trends search volume for the 5 indirect terms)

## 🚀 How to Run
1. Clone the repository.
2. Install dependencies: `pip install pandas scikit-learn matplotlib seaborn`
3. Create a `sample_data/` folder and add the 4 required CSV files listed above.
4. Run the preprocessing script: `python 01_preprocessing.py`
5. Run the modeling script: `python 02_modeling.py`

---
*Built by Luke Xie | 8th Grade Engineering Research*
