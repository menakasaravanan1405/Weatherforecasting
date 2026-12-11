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

# Create visualization folder
vis_folder = os.path.join(
    BASE_DIR,
    "OUTPUT",
    "VISUALIZATION"
)

os.makedirs(vis_folder, exist_ok=True)

print("VISUALIZATION STARTED")
print(df.columns)

# Temperature Distribution
if "temperature" in df.columns:
    plt.figure(figsize=(8, 5))
    sns.histplot(df["temperature"], kde=True)
    plt.title("Temperature Distribution")
    plt.savefig(os.path.join(vis_folder, "temperature.png"))
    plt.close()

# Rainfall Distribution
if "rainfall" in df.columns:
    plt.figure(figsize=(8, 5))
    sns.histplot(df["rainfall"], kde=True)
    plt.title("Rainfall Distribution")
    plt.savefig(os.path.join(vis_folder, "rainfall.png"))
    plt.close()

# Temperature vs Humidity
if "temperature" in df.columns and "humidity" in df.columns:
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="temperature", y="humidity")
    plt.title("Temperature vs Humidity")
    plt.savefig(os.path.join(vis_folder, "temperature_humidity.png"))
    plt.close()

# Correlation Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm"
)
plt.title("Weather Feature Correlation")
plt.savefig(os.path.join(vis_folder, "correlation.png"))
plt.close()

print("\nVISUALIZATION COMPLETED SUCCESSFULLY!")