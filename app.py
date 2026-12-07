import streamlit as st
import pandas as pd 
import subprocess
st.title("Sales Pipline Dashboard")
if st.button("Run Cleaning Pipeline"):
    subprocess.run(["python","Clean_data.py"],check=True)
    st.success("Pipeline finished and Clean_data.csv updated!")

df=pd.read_csv("Clean_data.csv") 
df["Sales"]= df["Quantity"]* df["Price"]
st.metric("Total Sales",f"{df['Sales'].sum():,.0f}")
st.subheader("Sales by Category")
st.bar_chart(df.groupby("Category")["Sales"].sum())
st.dataframe(df)
