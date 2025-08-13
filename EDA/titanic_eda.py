# Titanic EDA using cleaned dataset with encoding for heatmap
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the Cleaned Dataset
df = pd.read_csv("titanic_cleaned.csv")  # Ensure this file is in the same folder
print(" Titanic dataset loaded successfully!\n")

# 2. Encode categorical variables for correlation
df_encoded = df.copy()
df_encoded['Sex'] = df_encoded['Sex'].map({'male': 0, 'female': 1})
df_encoded['Embarked'] = df_encoded['Embarked'].map({'S': 0, 'C': 1, 'Q': 2})

# 3. Dataset Overview
print("Shape of dataset:", df.shape)
print("\nFirst 5 rows:\n", df.head())
print("\nData Info:")
print(df.info())
print("\nStatistical Summary:\n", df.describe())

# 4. Exploratory Data Analysis

# Age Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['Age'], kde=True, color='skyblue')
plt.title("Age Distribution")
plt.show()

# Survival Count
sns.countplot(x='Survived', data=df)
plt.title("Survival Count")
plt.show()

# Gender vs Survival
sns.countplot(x='Sex', hue='Survived', data=df)
plt.title("Survival by Gender")
plt.show()

# Class vs Survival
sns.countplot(x='Pclass', hue='Survived', data=df)
plt.title("Survival by Passenger Class")
plt.show()

# Correlation Heatmap (including encoded categorical columns)
numeric_df = df_encoded.select_dtypes(include=['int64', 'float64'])
plt.figure(figsize=(10,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 5. Insights
print("\nInsights from Analysis:")
print("1. Females had higher survival rates than males.")
print("2. Passengers in higher classes (1st) had better survival chances.")
print("3. Younger passengers tended to survive more.")
print("4. Fare, Passenger Class, and Gender are strongly correlated with survival.")
