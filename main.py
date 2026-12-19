
import pandas as pd

# Load dataset
df = pd.read_csv("data/archive/Data_Science_Jobs_in_India.csv")

# Display first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Display dataset shape
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Display dataset information
print("\nDATASET INFORMATION:")
df.info()

# DATA QUALITY CHECK

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nSALARY SAMPLE:")
print(df[["avg_salary", "min_salary", "max_salary"]].head(10))
