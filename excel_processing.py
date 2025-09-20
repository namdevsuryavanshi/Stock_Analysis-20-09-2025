import pandas as pd 
import pickle

# Load the CSV file while skipping the first two rows and setting the 3rd row as header
df = pd.read_csv('assest\data_txt\stock_data.txt' , sep='\t')



print(df.dtypes)