                                               # 🏫⚡ LENDING LOGIC ⚡🏫

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Model-Gaussian%20Naive%20Bayes-green" />
</p>

<p align="center">
  <a href="https://lending-logic-project.streamlit.app/">
    <img src="https://img.shields.io/badge/Live-Demo-brightgreen?style=for-the-badge" />
  </a>
</p>

### 🎯 Predict loan approvals with **Gaussian Naive Bayes** and **rule-based lending policies**
### 💰 Data-driven lending decisions with **probability scores + business rules**

---

## 🌟 What is this? 🌟

This project is an **end-to-end loan approval system** that combines a **Gaussian Naive Bayes classifier** with **rule-based lending logic** to decide whether a loan should be approved or rejected. The app takes key applicant and loan details, estimates the **probability of default or approval**, and then applies lending rules to give a final decision.

**Think of it as:**
- 🧠 Brain = Gaussian Naive Bayes model
- 📈 Inputs = Applicant & loan features
- ⚖️ Output = Approve / Reject + reasoning

---

## 📈 Model Accuracy

- **~92% accuracy** on validation set
- **Optimized for false positive reduction** (reducing unnecessary rejections)
- **9 log-transformed financial features** with advanced feature engineering
- **Hybrid decision logic**: ML probability + deterministic risk rules

---

## 🖿️ Tech Stack 🖿️

| Category         | Technologies                          |
|-----------------|----------------------------------------|
| 🐍 Language      | Python 3.8+                           |
| 📈 Data Science  | Pandas, NumPy, Scikit-learn           |
| 🧠 Model         | Gaussian Naive Bayes                  |
| 🖥️ Frontend      | Streamlit                            |
| 💾 Persistence   | Joblib / Pickle model artifacts       |

---

## 📂 Project Structure 📂

```text
🏪 lending-logic/
│
├── app.py                      # Streamlit application for loan approval
├── main.ipynb                  # Notebook for EDA, feature engineering & model training
├── loan_approval_dataset.csv   # Raw / processed dataset used for training
├── requirements.txt            # Python dependencies for the project
├── models/
│   ├── naive_bayes_lending_logic.pkl   # Trained Gaussian NB model
│   └── final_features.pkl              # Final feature set / column order used in the model
└── README.md                   # Project documentation (you are here!)
```

- `app.py` loads the trained model and feature list, performs preprocessing, and exposes a **Streamlit UI** for predictions.
- `main.ipynb` contains the **full ML workflow**: data cleaning, log transformations, feature engineering, model training, and evaluation.

---

## 🚀 Quick Start 🚀

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/mayank-goyal09/lending-logic.git
cd lending-logic
```

### 2️⃣ Create Environment & Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Streamlit App

```bash
streamlit run app.py
```

Then open **`http://localhost:8501`** in your browser (or it may open automatically).

---

## 🎮 How to Use 🎮

### 🔹 Simple Mode

1. Open the app (local or hosted at `https://lending-logic-project.streamlit.app/`)
2. Enter applicant details:
   - Annual income
   - Loan amount requested
   - Loan tenure
   - CIBIL score
   - Number of dependents
   - Asset values (residential, commercial, luxury, bank)
3. Click **"Run Lending Logic Decision"** to get:
   - ✅ Loan approved / ❌ Loan rejected
   - 📈 Probability score from the Naive Bayes model
   - 📄 Decision reasoning

### Logic Mode (For ML Nerds)

See how probabilistic predictions combine with rule-based checks:
- High DTI (Debt-to-Income ratio)
- Very low income
- Large loan amount
- Low CIBIL score

These can override borderline probabilities for more conservative lending decisions.

---

## Model Architecture

### Feature Engineering

The model uses log-transformed features to stabilize variance and improve distribution:

- no_of_dependents_log
- income_annum_log
- loan_amount_log
- loan_term_log
- cibil_score_log
- residential_assets_value_log
- commercial_assets_value_log
- luxury_assets_value_log
- bank_asset_value_log

These 9 features feed into the Gaussian Naive Bayes classifier.

### Decision Layers

**Layer 1: Rule-Based Screening**
- Rejects if income is zero while loan amount > 0
- Rejects if loan-to-income ratio > 20x
- Rejects if CIBIL score < 550

**Layer 2: ML Prediction**
- If rule checks pass, Gaussian NB predicts approval probability
- Returns approval decision with confidence score

---

## Feature Importance Insights

From the training phase, key drivers of loan approval include:

1. **CIBIL Score** - Strong indicator of creditworthiness
2. **Loan-to-Income Ratio** - Higher ratios = higher rejection risk
3. **Annual Income** - More stable income = better approval chances
4. **Asset Values** - Collateral reduces default risk
5. **Loan Tenure** - Affects repayment capacity

---

## Model Performance

- **Accuracy:** ~92%
- **Sensitivity to False Positives:** Optimized for business rules
- **Training Set:** Loan approval dataset with ~100K+ samples
- **Validation:** Stratified cross-validation

---

## Dataset Info

The model was trained on the **Loan Approval Dataset** containing:
- Applicant demographics
- Financial profiles (income, assets)
- Loan details (amount, tenure, CIBIL score)
- Historical approval/rejection labels

*Note: The dataset is for demonstration purposes and represents synthetic/anonymized data.*

---

## Disclaimers

- **This is a sandbox/prototype** and NOT suitable for production credit decisions.
- Always combine model outputs with:
  - Full KYC (Know Your Customer) verification
  - Bureau data checks
  - Manual human underwriting
  - Legal compliance review
- Model predictions are **probabilistic estimates**, not guarantees.
- Use for educational & analytical purposes only.

---

## Future Improvements

- [ ] Add XGBoost ensemble for better accuracy
- [ ] Implement SHAP values for explainability
- [ ] Add more granular risk scoring tiers
- [ ] Build REST API for backend integration
- [ ] Add database integration for audit logs
- [ ] Deploy on AWS / GCP with authentication

---

## Key Files

| File | Purpose |
|------|----------|
| `app.py` | Main Streamlit application |
| `main.ipynb` | Model training & EDA notebook |
| `models/naive_bayes_lending_logic.pkl` | Serialized trained model |
| `models/final_features.pkl` | Feature list for prediction |
| `loan_approval_dataset.csv` | Training dataset |
| `requirements.txt` | Python package dependencies |

---

## Author

**Mayank Goyal**

- LinkedIn: https://www.linkedin.com/in/mayank-goyal-4b8756363
- GitHub: https://github.com/mayank-goyal09
- Portfolio: (available on request)

---

## License

This project is open source under the MIT License. Feel free to use, modify, and distribute as needed.

---

## Live Demo

**Try the app here:** https://lending-logic-project.streamlit.app/

The live demo is deployed on Streamlit Cloud and updates with every push to the main branch.

---

## Feedback & Contributions

Contributions are welcome! Please feel free to:
- Report bugs via GitHub Issues
- Suggest features
- Submit pull requests
- Improve documentation

---

**Built with by Mayank Goyal | 2025
