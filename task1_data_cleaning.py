import pandas as pd
import os

# 1. Load the raw dataset
with open("marketing_campaign.1.csv", "r", encoding="utf-8-sig") as file:
    lines = file.readlines()

# Remove quotation marks
lines = [line.strip().replace('"', '') for line in lines]

# Split using the literal \t characters
headers = lines[0].split("\t")
data = [line.split("\t") for line in lines[1:]]

# Create DataFrame
df = pd.DataFrame(data, columns=headers)

print("Original Dataset Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

# 2. Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 3. Check duplicates
print("\nDuplicate Rows Before Cleaning:")
print(df.duplicated().sum())

# 4. Remove duplicates
df = df.drop_duplicates()

# 5. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# IMPORTANT: show column names
print("\nColumn Names:")
print(df.columns.tolist())

# 6. Convert date column
df["dt_customer"] = pd.to_datetime(
    df["dt_customer"],
    errors="coerce",
    dayfirst=True
)

# 7. Convert income to numeric
df["income"] = pd.to_numeric(
    df["income"],
    errors="coerce"
)

# 8. Fill missing income
df["income"] = df["income"].fillna(
    df["income"].median()
)

# 9. Clean text
df["education"] = df["education"].str.strip().str.title()

df["marital_status"] = (
    df["marital_status"]
    .str.strip()
    .str.title()
)

# 10. Check missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 11. Check duplicates
print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

# 12. Create output folder
os.makedirs("output", exist_ok=True)

# 13. Save cleaned dataset
df.to_csv(
    "output/cleaned_customer_personality.csv",
    index=False
)

print("\nCleaning completed successfully!")
print("Cleaned dataset saved in output folder.")