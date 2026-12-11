import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project root folder
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# Load cleaned dataset
csv_file = os.path.join(
    BASE_DIR,
    "OUTPUT",
    "cleaned_weather_data.csv"
)

df = pd.read_csv(csv_file)

print("EDA ANALYSIS STARTED")

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Values:")
print(df.duplicated().sum())

# Output folder
eda_folder = os.path.join(
    BASE_DIR,
    "OUTPUT",
    "EDA_RESULTS"
)

os.makedirs(eda_folder, exist_ok=True)

# Correlation Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm"
)

plt.title("Weather Data Correlation")
plt.savefig(os.path.join(eda_folder, "correlation.png"))
plt.close()

# Histograms
df.hist(figsize=(12, 10))
plt.suptitle("Weather Data Distribution")
plt.tight_layout()
plt.savefig(os.path.join(eda_folder, "distribution.png"))
plt.close()

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")