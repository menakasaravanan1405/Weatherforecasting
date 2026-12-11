import pandas as pd
import os

# Project root folder
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# Excel file path
excel_file = os.path.join(
    BASE_DIR,
    "DATASET",
    "weather_data_tamilnadu.xlsx"
)

print("Loading file:")
print(excel_file)

# Load dataset
df = pd.read_excel(excel_file)

print("\nWEATHER FORECASTING PROJECT")
print("=" * 30)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())