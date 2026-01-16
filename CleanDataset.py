# ================================
# 1. Import Libraries
# ================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ================================
# 2. Load Dataset
# ================================
df = pd.read_csv("house_price.csv")

print("Original Dataset Shape:", df.shape)

# ================================
# 3. Identify Missing Values
# ================================
missing_before = df.isnull().sum()
missing_before = missing_before[missing_before > 0].sort_values(ascending=False)

print("\nMissing values before cleaning:\n")
print(missing_before)

# ================================
# 4. Visualize Missing Data (Bar Chart)
# ================================
plt.figure(figsize=(12,5))
missing_before.plot(kind='bar')
plt.title("Missing Values Before Cleaning")
plt.ylabel("Count")
plt.xlabel("Columns")
plt.show()

# ================================
# 5. Remove Columns with Extremely High Missing Values (>40%)
# ================================
threshold = 0.4 * len(df)
df = df.dropna(thresh=len(df) - threshold, axis=1)

print("\nShape after dropping high-missing columns:", df.shape)

# ================================
# 6. Separate Numerical & Categorical Columns
# ================================
num_cols = df.select_dtypes(include=[np.number]).columns
cat_cols = df.select_dtypes(include=['object']).columns

# ================================
# 7. Mean / Median Imputation (Numerical)
# ================================
for col in num_cols:
    if df[col].isnull().sum() > 0:
        df[col].fillna(df[col].median(), inplace=True)

# ================================
# 8. Mode Imputation (Categorical)
# ================================
for col in cat_cols:
    if df[col].isnull().sum() > 0:
        df[col].fillna(df[col].mode()[0], inplace=True)

# ================================
# 9. Validate Dataset After Cleaning
# ================================
missing_after = df.isnull().sum().sum()
print("\nTotal missing values after cleaning:", missing_after)

# ================================
# 10. Compare Before vs After
# ================================
print("\nBEFORE CLEANING:")
print("Columns:", len(missing_before))
print("Missing Values:", missing_before.sum())

print("\nAFTER CLEANING:")
print("Dataset Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())

# ================================
# 11. Final Dataset Preview
# ================================
df.head()
