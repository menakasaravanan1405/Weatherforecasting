import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="Weather Forecasting Dashboard",
    layout="wide"
)

st.title("🌦 Weather Forecasting Dashboard")
st.write("Tamil Nadu Weather Data Analysis")

# Dataset Path
DATA_FILE = "DATASET/weather_data_tamilnadu.xlsx"

try:
    df = pd.read_excel(DATA_FILE)

    st.success("Dataset Loaded Successfully!")

    # Dataset Preview
    st.header("Dataset Preview")
    st.dataframe(df.head())

    # Dataset Info
    st.header("Dataset Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", int(df.isnull().sum().sum()))

    # Statistics
    st.header("Statistical Summary")
    st.dataframe(df.describe())

    # Column Selection
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if len(numeric_cols) > 0:

        st.header("Feature Distribution")

        selected_col = st.selectbox(
            "Select Numeric Column",
            numeric_cols
        )

        fig, ax = plt.subplots(figsize=(8, 4))
        sns.histplot(df[selected_col], kde=True, ax=ax)
        ax.set_title(f"{selected_col} Distribution")

        st.pyplot(fig)

        st.header("Correlation Heatmap")

        fig2, ax2 = plt.subplots(figsize=(10, 6))

        sns.heatmap(
            df[numeric_cols].corr(),
            annot=True,
            cmap="coolwarm",
            ax=ax2
        )

        st.pyplot(fig2)

        st.header("Scatter Plot")

        col_x = st.selectbox(
            "Select X Axis",
            numeric_cols,
            key="x"
        )

        col_y = st.selectbox(
            "Select Y Axis",
            numeric_cols,
            index=min(1, len(numeric_cols)-1),
            key="y"
        )

        fig3, ax3 = plt.subplots(figsize=(8, 5))

        sns.scatterplot(
            data=df,
            x=col_x,
            y=col_y,
            ax=ax3
        )

        st.pyplot(fig3)

    st.header("Missing Values")
    st.dataframe(df.isnull().sum().reset_index())

except Exception as e:
    st.error(f"Error: {e}")