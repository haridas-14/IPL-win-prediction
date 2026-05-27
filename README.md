# 🏏 IPL Win Prediction

A Machine Learning-based web application that predicts the **winning probability of IPL teams during the second innings** using live match conditions.

This project uses **Logistic Regression** and provides real-time predictions through an interactive **Streamlit dashboard**.

---

## 📌 Project Overview

IPL matches are fast-paced and highly dynamic, where match outcomes can change quickly based on runs, wickets, and pressure situations.

This project predicts the **winning probability of the chasing team** using historical IPL match data and machine learning techniques.

The model analyzes match conditions and estimates the chances of winning in real time.

---

## 🎯 Objectives

- Develop an intelligent IPL win prediction system
- Predict win probability for the chasing team
- Provide real-time prediction results
- Build an interactive and user-friendly dashboard

---

## 📂 Dataset

Dataset Source: **Kaggle IPL Dataset**

The dataset contains:

- Match details
- Teams and venues
- Scores and innings information
- Overs completed
- Wickets lost
- Historical match results

The project mainly focuses on **second innings match data** to predict chasing outcomes.

---

## ⚙️ Working Procedure

### 1. Data Collection
Historical IPL match data collected from Kaggle.

### 2. Data Preprocessing
- Removed missing values
- Cleaned unnecessary columns
- Filtered useful match data

### 3. Feature Engineering
Created important features such as:

- Runs Remaining
- Overs Remaining
- Wickets Remaining
- Current Run Rate (CRR)
- Required Run Rate (RRR)

### 4. Model Training
Used **Logistic Regression** to train the prediction model.

### 5. Prediction
The trained model predicts the winning probability based on live match inputs.

---

## 🤖 Machine Learning Algorithm

### Logistic Regression

Logistic Regression is a supervised machine learning algorithm used for binary classification problems.

In this project, it predicts:

- Win
- Loss

based on current match conditions.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle / Joblib
- Jupyter Notebook

---

## 📊 Features

✅ Real-time IPL win prediction  
✅ Interactive Streamlit UI  
✅ Data preprocessing and feature engineering  
✅ Machine learning-based probability estimation  
✅ Easy-to-understand winning percentage output

---

## 📈 Results

The system successfully predicts the winning probability of IPL teams using live match conditions.

Key results:

- Quick real-time predictions
- Match factor analysis using run rate and wickets
- Easy visualization of winning percentage
- Useful for live match analysis

---

## 🚀 Future Enhancements

- Use advanced ML models such as Random Forest or XGBoost
- Include player-level performance analysis
- Improve prediction accuracy
- Add live API-based score integration
- Deploy the system on cloud platforms

---

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/haridas-14/IPL-win-prediction.git
```

Go to project folder:

```bash
cd IPL-win-prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run Streamlit app:

```bash
streamlit run app.py
```

---

## 👨‍💻 Team Members

- Dhayanithi Natrayan D R – 23BIT021
- Haridas M – 23BIT029
- Kavin R – 23BIT040
- Monika R – 23BIT060
- Tharun Ramesh – 23BCS179

---

## 📜 License

This project is developed for educational and learning purposes.
