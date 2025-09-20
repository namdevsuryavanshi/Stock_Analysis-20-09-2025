import os
import psycopg2
import pandas as pd

# Connect to the PostgreSQL database
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user=os.environ['POSTGRES_USERNAME'],
    password=os.environ["POSTGRES_PASSWORD"],
    database="data_assest"
)


# Define the query to get the best return in the last 6 months
query = """select distinct date
from "stocks_data" 
order by date desc
limit 1
"""

# Execute the query and load the result into a pandas DataFrame
try:
    df = pd.read_sql_query(query, conn)
    print("Best return in the last 6 months:")
    print(df)
finally:
    conn.close()


# import pickle

# with open('assest/data_pkl/2020_05_01_2020_06_15.pkl', 'rb') as f:
#     loaded_data = pickle.load(f)
# new_keys = {}
# counter = 1
# for i in loaded_data.keys():
#     if loaded_data[i] == None:
#         print(counter)
#     else:
#         print(counter)
#         counter = counter + 1
#         print(len(loaded_data[i]))


