import pandas as pd
import os

print("WEATHER DATA CLEANING")
print("-" * 30)

# Project root folder
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

excel_file = os.path.join(
    BASE_DIR,
    "DATASET",
    "weather_data_tamilnadu.xlsx"
)

output_file = os.path.join(
    BASE_DIR,
    "OUTPUT",
    "cleaned_weather_data.csv"
)

# Load dataset
df = pd.read_excel(excel_file)

print("\nOriginal Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill numeric missing values
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

# Fill text missing values
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna("Unknown")

# Save cleaned file
df.to_csv(output_file, index=False)

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
print("\nSaved to:")
print(output_file)