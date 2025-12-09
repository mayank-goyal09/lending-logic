# 🏦💰 LENDING LOGIC 💰🏦

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&size=28&duration=3000&pause=1000&color=36BCF7&center=true&vCenter=true&width=700&lines=AI-Powered+Loan+Approval+Engine;Smart+Credit+Risk+Assessment;Built+with+Naïve+Bayes+%26+Rules;Financial+Analytics+Platform+⚡)](https://git.io/typing-svg)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" />
</p>

<p align="center">
  <a href="https://lending-logic-project.streamlit.app/">
    <img src="https://img.shields.io/badge/Live-Demo-brightgreen?style=for-the-badge" />
  </a>
  <a href="https://github.com/mayank-goyal09/lending-logic/stargazers">
    <img src="https://img.shields.io/github/stars/mayank-goyal09/lending-logic?style=social" />
  </a>
  <a href="https://github.com/mayank-goyal09/lending-logic/network">
    <img src="https://img.shields.io/github/forks/mayank-goyal09/lending-logic?style=social" />
  </a>
</p>

---

## 🎯 **WHAT IS THIS?** 🎯

**Lending Logic** is an **AI-powered credit engine** that predicts **loan approval decisions** using **Gaussian Naïve Bayes** combined with **deterministic risk rules**. Input financial parameters and get instant credit screening results! 🤖💳

### ⚡ **Key Features**

✅ **Real-time Loan Approval Prediction** - Get instant decisions on loan applications  
✅ **Hybrid ML + Rule-Based Logic** - Combines ML probability with business rules  
✅ **CIBIL Score Integration** - Credit score-based risk assessment (300-900)  
✅ **Asset Valuation Analysis** - Evaluates residential, commercial, luxury & bank assets  
✅ **Log-Scaled Features** - Advanced feature engineering for optimal predictions  
✅ **Beautiful Streamlit Dashboard** - Interactive, user-friendly web interface  
✅ **Production-Grade Deployment** - Fully deployed on Streamlit Cloud  
✅ **~92% Accuracy** - Optimized with false positive reduction  

---

## 🛠️ **TECH STACK** 🛠️

| **Category** | **Technology** |
|---|---|
| 🐍 **Language** | Python 3.8+ |
| 📊 **Data Science** | Pandas, NumPy, Scikit-learn |
| 🎨 **Frontend** | Streamlit |
| 📈 **Visualization** | Matplotlib, Seaborn |
| 🧪 **ML Model** | Gaussian Naïve Bayes Classifier |
| 💾 **Persistence** | Pickle (Model Serialization) |
| ☁️ **Deployment** | Streamlit Cloud |

---

## 📂 **PROJECT STRUCTURE** 📂

```
🏦 lending-logic/
│
├── 📁 models/
│   ├── 💾 naive_bayes_lending_logic.pkl      # Trained Gaussian Naïve Bayes model
│   └── 💾 final_features.pkl                  # Feature list for predictions
│
├── 📄 app.py                           # Streamlit web application
├── 📔 main.ipynb                       # Model training & EDA notebook
├── 📊 loan_approval_dataset.csv        # Training dataset (~384 KB)
├── 📦 requirements.txt                 # Python dependencies
└── 📖 README.md                        # You are here!
```

---

## 🚀 **QUICK START** 🚀

### **Option 1: Run Live Demo** 🌐

Head to the live app here: **[Lending Logic - Live Demo](https://lending-logic-project.streamlit.app/)**

### **Option 2: Run Locally** 💻

#### **Step 1: Clone the Repository**
```bash
git clone https://github.com/mayank-goyal09/lending-logic.git
cd lending-logic
```

#### **Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

#### **Step 3: Run the Streamlit App**
```bash
streamlit run app.py
```

#### **Step 4: Open in Browser**
The app will automatically open at: **`http://localhost:8501`** 🌍

---

## 🎮 **HOW TO USE THE APP** 🎮

### **Input Financial Details:**

1. 📝 **Personal Information**
   - Number of Dependents (0-3)
   - Employment Type (Self-Employed / Salaried)

2. 💰 **Income & Loan Details**
   - Applicant Income (₹ Annual)
   - Loan Amount Requested (₹)
   - Loan Tenure (Days)

3. 📊 **Credit Score**
   - CIBIL Score (300-900 range)

4. 🏠 **Asset Valuations**
   - Residential Assets (₹)
   - Commercial Assets (₹)
   - Luxury Assets (₹)
   - Bank Assets (₹)

### **Get Results:**
✅ Instant **Approve/Reject** Decision  
✅ **Risk Score** (0-100)  
✅ **Confidence Probability**  
✅ **Decision Reasoning** (ML + Rules Applied)  

---

## 🧪 **HOW IT WORKS: THE DECISION PIPELINE** 🧪

```
┌─────────────────────────────────┐
│  1️⃣ FINANCIAL DATA INPUT       │ (User provides 9 parameters)
└──────────────┬──────────────────┘
               ↓
┌─────────────────────────────────┐
│  2️⃣ LOG FEATURE SCALING        │ (Normalizes large values)
└──────────────┬──────────────────┘
               ↓
┌─────────────────────────────────┐
│  3️⃣ GAUSSIAN NAÏVE BAYES MODEL │ (ML Prediction ~92% accuracy)
└──────────────┬──────────────────┘
               ↓
┌─────────────────────────────────┐
│  4️⃣ ML PROBABILITY SCORE       │ (Initial decision)
└──────────────┬──────────────────┘
               ↓
┌─────────────────────────────────┐
│  5️⃣ RULE-BASED RISK CHECKS    │ (Safety validation layer)
├─────────────────────────────────┤
│ • CIBIL Score < 600? → REJECT   │
│ • Debt-to-Income Ratio > 0.7?   │
│ • Insufficient Assets?          │
└──────────────┬──────────────────┘
               ↓
┌─────────────────────────────────┐
│  ✅ FINAL DECISION             │ (Approve or Reject)
└─────────────────────────────────┘
```

### **Key Components Explained:**

**🧠 Gaussian Naïve Bayes Classifier**
- Probabilistic ML algorithm trained on historical loan data
- Assumes feature independence (Naïve assumption)
- Efficient & interpretable predictions
- ~92% accuracy on test dataset

**📊 Log-Scaled Features**
- Transforms income, loan amounts using logarithmic scaling
- Handles large value ranges effectively
- Improves model stability & performance

**⚠️ Rule-Based Risk Layer**
- **Minimum CIBIL**: Score must be ≥ 600
- **Debt-to-Income Ratio**: Should be < 0.7 (recommended)
- **Asset Coverage**: Total assets should cover risk
- **Manual Overrides**: Business rules can override ML predictions

---

## 📊 **MODEL TRAINING** 📊

The ML model was trained using:

- **Dataset**: `loan_approval_dataset.csv` (Historical loan records)
- **Algorithm**: Gaussian Naïve Bayes Classifier
- **Features**: 9 numerical loan-related attributes
- **Target**: Binary classification (Approve = 1, Reject = 0)
- **Accuracy**: ~92% (optimized for low false positives)

### **Training Pipeline:**

See the complete training pipeline in **`main.ipynb`**:

1. 📥 Load & explore dataset
2. 🔍 Exploratory Data Analysis (EDA)
3. 🔧 Feature Engineering (log scaling)
4. 📊 Train-test split (80-20)
5. 🤖 Model training & validation
6. 📈 Performance evaluation
7. 💾 Model serialization (pickle)

---

## 📈 **PERFORMANCE METRICS** 📈

| Metric | Value |
|---|---|
| **Accuracy** | ~92% |
| **Precision** | High (Minimizes false positives) |
| **Recall** | Balanced |
| **Training Set Size** | 614 loan records |
| **Test Set Accuracy** | ~92% |

---

## 🔧 **DEPENDENCIES** 🔧

```python
numpy==1.23.5
pandas==1.5.3
scikit-learn==1.2.2
streamlit==1.28.1
matplotlib==3.7.1
seaborn==0.12.2
python-dateutil==2.8.2
pytz==2023.3
```

All dependencies are listed in **`requirements.txt`**

---

## 🎓 **LEARNING OUTCOMES** 🎓

This project demonstrates:

✅ **Machine Learning**: Gaussian Naïve Bayes classification  
✅ **Feature Engineering**: Log scaling & normalization  
✅ **Data Preprocessing**: Handling missing values, outliers  
✅ **Model Serialization**: Pickle for production deployment  
✅ **Web Development**: Building interactive Streamlit apps  
✅ **Business Logic**: Combining ML with rule-based systems  
✅ **Financial Analytics**: Credit risk assessment concepts  
✅ **Data Visualization**: EDA & dashboard creation  

---

## 🤝 **CONTRIBUTING** 🤝

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create a new branch**: `git checkout -b feature/your-feature`
3. **Make changes** and commit: `git commit -m 'Add feature'`
4. **Push to branch**: `git push origin feature/your-feature`
5. **Open a Pull Request** 🎉

### **Ideas for Contribution:**
- Improve model accuracy with advanced algorithms (XGBoost, Random Forest)
- Add more financial features
- Enhance UI/UX of the dashboard
- Add data visualization for model insights
- Implement API endpoints
- Add unit tests

---

## 📝 **LICENSE** 📝

This project is licensed under the **MIT License** - see the LICENSE file for details.

---

## 👨‍💻 **AUTHOR** 👨‍💻

**Mayank Goyal**
- 📧 Email: [mayank.goyal09@gmail.com](mailto:mayank.goyal09@gmail.com)
- 🔗 GitHub: [@mayank-goyal09](https://github.com/mayank-goyal09)
- 💼 LinkedIn: [Mayank Goyal](https://linkedin.com/in/mayank-goyal09)

---

## 🌟 **SUPPORT & FEEDBACK** 🌟

If you found this project helpful:

⭐ **Please star this repository** to show your support!  
💬 **Share feedback** or suggestions via GitHub Issues  
🐛 **Report bugs** if you encounter any problems  
🚀 **Follow for more ML projects** coming soon!  

---

## 📚 **FURTHER READING** 📚

- [Gaussian Naïve Bayes Documentation](https://scikit-learn.org/stable/modules/naive_bayes.html)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Feature Scaling in ML](https://scikit-learn.org/stable/modules/preprocessing.html)
- [Loan Approval Systems](https://en.wikipedia.org/wiki/Credit_scoring)

---

<p align="center">
  <b>Made with ❤️ by Mayank Goyal | 2024</b>
</p>

<p align="center">
  <img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="300">
</p>
