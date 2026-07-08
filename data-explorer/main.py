import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Data Explorer", layout="wide")

st.title("Data Explorer")
st.markdown("Upload a CSV or Excel file to explore your data.")

uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx"])

if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df, use_container_width=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Rows", df.shape[0])
    with col2:
        st.metric("Columns", df.shape[1])
    with col3:
        st.metric("Missing Values", int(df.isna().sum().sum()))

    st.subheader("Summary Statistics")
    st.dataframe(df.describe(include="all"), use_container_width=True)

    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    if numeric_cols:
        st.subheader("Distribution")
        col = st.selectbox("Select a column to visualize", numeric_cols)
        st.bar_chart(df[col].value_counts().sort_index())
else:
    st.info("Upload a file to get started.")
