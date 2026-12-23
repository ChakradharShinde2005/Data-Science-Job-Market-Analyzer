
import pandas as pd

# Load dataset
df = pd.read_csv("data/archive/Data_Science_Jobs_in_India.csv")

# Original dataset information
print("ORIGINAL DATASET SHAPE:")
print(df.shape)

print("\nORIGINAL COLUMNS:")
print(df.columns.tolist())

# Remove unnecessary column
df = df.drop(columns=["Unnamed: 0"])

# Convert salary columns into numeric values
salary_columns = ["avg_salary", "min_salary", "max_salary"]

for col in salary_columns:
    df[col] = (
        df[col]
        .str.replace("L", "", regex=False)
        .str.strip()
        .astype(float)
    )

# Display cleaned dataset
print("\nCLEANED DATASET - FIRST 5 ROWS:")
print(df.head())

# Display cleaned dataset shape
print("\nCLEANED DATASET SHAPE:")
print(df.shape)

# Check column names
print("\nCLEANED COLUMNS:")
print(df.columns.tolist())

# Check data types
print("\nCLEANED DATA TYPES:")
print(df.dtypes)

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Salary analysis sample
print("\nCLEANED SALARY SAMPLE:")
print(df[["avg_salary", "min_salary", "max_salary"]].head(10))
# Save cleaned dataset
df.to_csv("data/cleaned_data.csv", index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")
# DAY 3 - EXPLORATORY DATA ANALYSIS

# Load cleaned dataset
df = pd.read_csv("data/cleaned_data.csv")

print("\nEDA DATASET LOADED SUCCESSFULLY!")

print("\nDATASET OVERVIEW:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nDATASET SUMMARY:")
print(df.describe())
# TOP 10 COMPANIES ANALYSIS

top_companies = df["company_name"].value_counts().head(10)

print("\nTOP 10 COMPANIES:")
print(top_companies)
print("\nCOMPANY RECORD COUNT DISTRIBUTION:")
print(df["company_name"].value_counts().value_counts().sort_index())