import streamlit as st
import pandas as pd

st.title("CSV Data Analysis")

file = st.file_uploader("Upload CSV File", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    st.subheader("Complete Dataset")
    st.dataframe(df)

    st.subheader("First 5 Rows")
    st.dataframe(df.head())

    st.subheader("Last 5 Rows")
    st.dataframe(df.tail())

    st.subheader("Null Values")
    st.dataframe(df.isnull())

    st.subheader("Null Values Count")
    st.write(df.isnull().sum())

    st.success("CSV File Uploaded Successfully!")