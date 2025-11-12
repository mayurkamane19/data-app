

# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📊 Data Visualization Dashboard")

# Upload CSV
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("Dataset Preview")
    st.write(df.head())

    # Show basic info
    st.subheader("Data Summary")
    st.write(df.describe())

    # Select column for visualization
    column = st.selectbox("Select a column to visualize", df.columns)

    # Plot
    st.subheader(f"Histogram for {column}")
    fig, ax = plt.subplots()
    sns.histplot(df[column], kde=True, ax=ax)
    st.pyplot(fig)
else:
    st.info("👆 Upload a CSV file to get started.")
