import pandas as pd
from streamlit import dataframe

dataframe = pd.read_excel("../dataset/SalesTransactions/SalesTransactions.xlsx")

print(dataframe)