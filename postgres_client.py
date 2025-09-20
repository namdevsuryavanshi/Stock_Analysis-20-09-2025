import psycopg2
import os 

# Connect to a specific database
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user=os.environ['POSTGRES_USERNAME'],           # change if needed
    password=os.environ["POSTGRES_PASSWORD"],  # replace with your actual password
    database="data_assest"   # replace with the name of your DB
)


table_name = 'stocks_data'
schema = {
    'company_token': 'INTEGER',
    'date': 'TIMESTAMP',
    'open': 'NUMERIC(10, 2)',
    'close': 'NUMERIC(10, 2)',
    'volume': 'BIGINT'
}

# ---- Step 2: Generate CREATE TABLE SQL ----
columns_sql = ",\n  ".join([f"{col} {dtype}" for col, dtype in schema.items()])
create_table_sql = f"CREATE TABLE IF NOT EXISTS {table_name} (\n  {columns_sql}\n);"


cursor = conn.cursor()
cursor.execute(create_table_sql)
conn.commit()
print(f"✅ Table '{table_name}' created successfully.")

if conn:
    cursor.close()
    conn.close()