# House Price Data Cleaning & Missing Value Handling

## 📌 Objective
The goal of this task is to perform **data cleaning and missing value handling** on the **House Prices dataset** to improve data quality before applying machine learning models.

---

## 📂 Dataset
**House Prices – Advanced Regression Techniques (Kaggle)**  
- File used: `train.csv`
- Rows: 1460  
- Columns: 81  
- Target variable: `SalePrice`

---

## 🛠️ Tasks Performed
1. Loaded the dataset and identified missing values using `.isnull().sum()`
2. Visualized missing data patterns using bar charts
3. Applied **median imputation** for numerical columns
4. Applied **mode imputation** for categorical columns
5. Removed columns with extremely high missing values
6. Validated the dataset after cleaning
7. Compared dataset size and quality **before vs after** cleaning

---

## 🔧 Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

---

## 📊 Data Cleaning Approach
- Columns with excessive missing values were removed to avoid noise.
- Numerical features were filled using **median** to handle skewed distributions.
- Categorical features were filled using **mode** to preserve category frequency.
- Final validation confirmed no missing values remained.

---

## 📈 Outcome
- Improved dataset quality
- Reduced missing values to zero
- Prepared dataset for machine learning modeling

---

## ▶️ How to Run
1. Clone the repository
2. Download `train.csv` from Kaggle
3. Place it in the project directory
4. Run the notebook or Python script

---

## 📎 Note
The dataset is not included in this repository due to size constraints.  
Please download it from Kaggle:
**House Prices – Advanced Regression Techniques**

---

## 👤 Author
**Rachit Hada**

