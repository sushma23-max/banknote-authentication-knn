
# 💵 Banknote Authentication Using KNN

## 📌 Project Overview

This project uses Machine Learning to classify banknotes as **Genuine or Forged** using the K-Nearest Neighbors (KNN) classification algorithm.

A Streamlit web application allows users to enter banknote measurements and receive real-time predictions.

## 🎯 Problem Statement

To develop a machine learning model that can identify whether a banknote is genuine or forged based on four numerical features extracted from banknote images.

## 📊 Dataset Information

**Dataset:** Banknote Authentication Dataset (UCI Machine Learning Repository)

The dataset contains four input features and one target variable.

| Feature | Description |
|---|---|
| Variance | Wavelet-transformed image variance |
| Skewness | Wavelet-transformed image skewness |
| Curtosis | Wavelet-transformed image kurtosis |
| Entropy | Image entropy |
| Class | 0 = Genuine, 1 = Forged |

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## ⚙️ Project Workflow

1. Dataset loading
2. Data exploration and analysis (EDA)
3. Statistical analysis and visualization
4. Feature selection
5. Train-test splitting
6. Feature scaling using StandardScaler
7. KNN model development
8. Model evaluation
9. K-value experimentation
10. Model and scaler serialization using Joblib
11. Streamlit application development

## 🤖 Model Development

The K-Nearest Neighbors algorithm was used for binary classification.

- Algorithm: K-Nearest Neighbors (KNN)
- Final selected K value: 5
- Scaling technique: StandardScaler
- Model saving: Joblib

## 📈 Model Evaluation

The model was evaluated using:

- Accuracy Score
- Confusion Matrix
- Classification Report
- Precision
- Recall
- F1-score

### K-Value Experiment

The following K values were tested:

**1, 3, 5, 7, 9, 11**

All six tested K values achieved 100% test accuracy in this experiment. Therefore, accuracy alone did not identify a unique best K value.

Both custom KNN and Scikit-learn KNN achieved 100% accuracy on the test dataset in this experiment.

## 🌐 Streamlit Web Application

The project includes an interactive web application where users can enter:

- Variance
- Skewness
- Curtosis
- Entropy

After clicking the **Predict Banknote** button, the application displays whether the banknote is genuine or forged.

## 📁 Project Structure

```text
Banknote_KNN_Project/
│
├── app.py
├── banknote_knn_model.pkl
├── banknote_scaler.pkl
├── requirements.txt
├── data_banknote_authentication.txt
└── Banknote_KNN_Classification.ipynb
```

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/sushma23-max/banknote-authentication-knn.git
```

### 2. Navigate to the project folder

```bash
cd banknote-authentication-knn
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

## 📌 Conclusion

This project demonstrates the application of the K-Nearest Neighbors algorithm for banknote authentication.

The trained model and feature scaler are saved using Joblib and integrated into a Streamlit web application for interactive predictions.

The project provides practical experience in data preprocessing, exploratory data analysis, machine learning model development, evaluation, and deployment.

---

**Project:** Banknote Authentication Using KNN  
**Author:** Sushma  
**Technology:** Machine Learning | Python | Streamlit
