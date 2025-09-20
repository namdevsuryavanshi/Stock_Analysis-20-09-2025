import pandas as pd
from sqlalchemy import create_engine

# Read the tab-separated TXT file
df = pd.read_csv(r'assest\data_txt\stock_data.txt', sep='\t')
df.rename(columns={
    'Token_number': 'company_token',
    'Date': 'date',
    'Open': 'open',
    'Close': 'close',
    'Volume': 'volume'
}, inplace=True)

# Optional: Convert 'date' column to datetime
df['date'] = pd.to_datetime(df['date'])

# Define your PostgreSQL connection parameters
db_config = {
    'user': 'postgres',
    'password': 'namdev20',
    'host': 'localhost',
    'port': '5432',
    'database': 'data_assest'
}

# Create the connection string
connection_string = f"postgresql+psycopg2://{db_config['user']}:{db_config['password']}@" \
                    f"{db_config['host']}:{db_config['port']}/{db_config['database']}"

# Create SQLAlchemy engine
engine = create_engine(connection_string)

# Table name
table_name = 'stocks_data'

print('started')
# Upload DataFrame to PostgreSQL (append or replace depending on your use-case)
df.to_sql(table_name, engine, if_exists='append', index=False)
print('completed')