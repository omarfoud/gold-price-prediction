# 🟡 Gold Price Prediction with Random Forest

This project applies a **Random Forest Regressor** to predict the price of gold (`GLD`) based on historical financial and market indicators. The dataset undergoes preprocessing, correlation analysis, and model training to evaluate prediction performance.

---

## 📂 Project Structure

├── gold_price.py # Main script (data loading, training, evaluation, visualization)
├── gld_price_data.csv # Dataset (historical gold price data with features)
├── requirements.txt # Dependencies
└── README.md # Project documentation

---

## ⚙️ Requirements

Install dependencies using:

```bash
pip install -r requirements.txt

🚀 How to Run

Clone the repository:

git clone https://github.com/omarfoud/gold-price-prediction.git
cd gold-price-prediction

Run the script:

python gold_price.py

Outputs:

Console prints:

R² Score of the Random Forest model

Visualization:

Actual vs Predicted gold prices plot

🔬 Approach

Data Preparation:

Converted Date column to datetime.

Correlation analysis of features with target (GLD).

Features:

All numeric columns except Date and target (GLD).

Model:

Random Forest Regressor (n_estimators=300).

Evaluation:

R² Score on test data

Plot comparing actual vs predicted prices

📊 Example Output

R2 Score: 0.987
(Score may vary depending on random split.)

📌 Dataset

The dataset (gld_price_data.csv) contains historical gold prices and other related features.

Date: Trading date

GLD: Gold ETF price (target variable)

Other features: Market indices and financial indicators

🤝 Contribution

Contributions are welcome! Open an issue or submit a pull request to improve the project.