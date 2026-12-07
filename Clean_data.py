import pandas as pd
df=pd.read_csv("DATA PRO.csv")
print(df.head())
print(df.info())
df=df.drop_duplicates()
df["Price"]=df["Price"].fillna(df["Price"].mean())
df["City"]=df["City"].fillna("Unknown")
df["OrderDate"]=pd.to_datetime(df["OrderDate"],errors="coerce")
print("\n---Cleaned Info---")
print(df.info())
print("\n---Sample OrderDate---")
print(df["OrderDate"])
df["OrderDate"]=pd.to_datetime(df["OrderDate"],format="mixed",errors="coerce")
df.to_csv("Clean_data.csv",index=False)
print("\n---Saved Clean_data.csv---")
from sqlalchemy import create_engine
import urllib
server = r".\SQLEXPRESS"
database = "DataEng_Project"
params= urllib.parse.quote_plus(f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;")
enging=create_engine(f"mssql+pyodbc:///?odbc_connect={params}")
df.to_sql("Clean_Sales",con=enging,if_exists="replace",index=False)
print("\---Loaded to SQL Server---")
