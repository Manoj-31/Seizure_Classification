# Seizure Classification Using Machine Learning and EEG Data

## 📌 Project Overview
This project focuses on the **classification of epileptic seizures** using machine learning techniques applied to **EEG-derived features**. The task is formulated as a **binary classification problem**, distinguishing between:

- **Normal state (0)**
- **Seizure state (1)**

Multiple classifiers were implemented and evaluated to compare their performance, with an emphasis on accuracy, F1-score, and precision for seizure detection.

---

## 🧠 Dataset Description
- **Input Features:** `x0` to `x16` (real-valued EEG features)
- **Target Variable:** `y`
  - `0` → Normal
  - `1` → Seizure

### Data Preprocessing
- Verified that there are **no missing or null values**
- All features were retained as they contribute to prediction
- Dataset split into:
  - `X_train`, `X_test`
  - `Y_train`, `Y_test`

No additional scaling or feature elimination was applied.

---

## ⚙️ Models Implemented

### 1️⃣ Decision Tree Classifiers (ChefBoost)
Decision Tree models were implemented using the **ChefBoost** library, which supports multiple splitting criteria:

| Criterion | Algorithm |
|---------|-----------|
| Information Gain | ID3 |
| Gain Ratio | C4.5 |
| Gini Index | CART |

🔗 ChefBoost GitHub: https://github.com/serengil/chefboost

#### Important Note
Since the target variable `y` is numeric, it was temporarily converted to a **categorical (string)** format during training to ensure the model performed classification rather than regression.

- `random_state = 1` was used for consistency
- Trained trees are stored as a Python script (`rules.py`) containing nested `if–else` logic

#### Performance Summary

| Model | Accuracy | F1 Score |
|------|----------|----------|
| Information Gain | 0.9409 | 0.94 |
| Gain Ratio | 0.9168 | 0.92 |
| Gini Index | 0.9373 | 0.94 |

📊 **Observation:**  
Information Gain and Gini Index show similar performance, while Gain Ratio performs comparatively worse on this dataset.

---

### 2️⃣ K-Nearest Neighbors (KNN)
The **KNN classifier** was implemented using **scikit-learn**, as ChefBoost does not support KNN.

🔗 scikit-learn reference:  
https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html

#### Experimentation
- Tested values of `k = 1, 3, 5, ..., 15`
- Accuracy decreased as `k` increased

#### Best Result
- **k = 1**
- **Accuracy:** 0.9964
- **F1 Score:** 1.00

---

## 🏆 Results & Conclusion
Among all evaluated models:

- **KNN (k = 1)** achieved the **best performance**
- It significantly outperformed Decision Tree models in:
  - Accuracy
  - F1 Score
  - Precision for seizure detection

This is particularly important in medical applications, where **high precision for seizure detection** is critical to minimize false positives.

📌 **Final Conclusion:**  
K-Nearest Neighbors with `k = 1` is the most effective model for this seizure classification task.

---

## 🛠️ Technologies Used
- Python
- scikit-learn
- ChefBoost
- NumPy / Pandas (data handling)

---

## 📄 Full Report
The complete project report with detailed explanations and classification results is available here:

📘 **[Seizure Classification Report (PDF)](Seizure Classification Report.pdf)**

---

## 👤 Author
**Sai Manoj Kumar Penikalapati**  
MSc Artificial Intelligence  
University of Galway  
Student ID: 25241477