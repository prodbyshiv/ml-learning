# ======================================
# DAY 2 - NUMPY, PANDAS & MATPLOTLIB
# TITANIC DATASET PRACTICAL
# ======================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# PART 1: NUMPY
print("===== NUMPY =====")

arr = np.array([10, 20, 30, 40, 50])

print("Array:", arr)
print("Dimensions:", arr.ndim)
print("Shape:", arr.shape)
print("Mean:", np.mean(arr))
print("Standard Deviation:", np.std(arr))


# PART 2: LOAD DATASET
print("\n===== LOADING DATASET =====")

df = pd.read_csv("train.csv")

print(df.head())


# PART 3: DATA INSPECTION
print("\n===== DATA INSPECTION =====")

print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

df.info()

print("\nStatistics:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())


# PART 4: DATA CLEANING
print("\n===== DATA CLEANING =====")

df["Age"] = df["Age"].fillna(df["Age"].median())

df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)

df.drop(columns=["Cabin"], inplace=True)

df.drop_duplicates(inplace=True)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# PART 5: VISUALIZATION

# Chart 1: Survival by Gender
survival_by_sex = df.groupby("Sex")["Survived"].mean()

survival_by_sex.plot(kind="bar")

plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Chart 2: Age Distribution
plt.hist(df["Age"], bins=20, edgecolor="black")

plt.title("Passenger Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Chart 3: Age vs Fare
survived = df[df["Survived"] == 1]
not_survived = df[df["Survived"] == 0]

plt.scatter(survived["Age"], survived["Fare"],
            label="Survived", alpha=0.5)

plt.scatter(not_survived["Age"], not_survived["Fare"],
            label="Not Survived", alpha=0.5)

plt.title("Age vs Fare")
plt.xlabel("Age")
plt.ylabel("Fare")
plt.legend()
plt.tight_layout()
plt.show()


# PART 6: SAVE CLEANED DATASET
df.to_csv("titanic_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")