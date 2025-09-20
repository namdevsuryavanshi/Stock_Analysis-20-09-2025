
from angelone_client  import SmartAPIHandler 
import pandas as pd
import pickle
import os 


def all_company_data_pkl(company_token_csv_path, start_date , end_date , data_frequency = "ONE_DAY"):
    pkl_file_name = f"assest/data_pkl/{start_date[:10].replace('-', '_')}_{end_date[:10].replace('-', '_')}.pkl"
    smart_api_handler = SmartAPIHandler()
    df = pd.read_csv(company_token_csv_path)
    tokens = df['Token']
    counter = 0 

    company_data = {}
    if smart_api_handler.authenticate():
        print(smart_api_handler.authenticate())
        for company_token in tokens:
            hist_data = smart_api_handler.fetch_historical_data( "NSE",str(company_token),data_frequency,start_date, end_date)
            if hist_data:
                print( len(hist_data) , counter ,df[df['Token'] == company_token]['CompanyName'])
            counter = counter + 1   
            company_data[company_token] = hist_data
            time.sleep(0.3)


    with open(pkl_file_name, 'wb') as f:
        pickle.dump(company_data, f)

    print(f'Data Saved As {pkl_file_name}')
    
    return pkl_file_name  




def save_txt_file(dictionary_file_name_pkl ):

    base_name = os.path.splitext(os.path.basename(dictionary_file_name_pkl))[0]
    # Add .txt extension
    text_file_name = f"assest/data_txt/{base_name}" + ".txt"
    with open(dictionary_file_name_pkl, 'rb') as f:
        loaded_data = pickle.load(f)


    # Convert to DataFrame
    all_data = []
    for token, rows in loaded_data.items():
        for row in rows:
            date_str, open_, high, low, close, volume = row
            all_data.append([token, date_str, open_, close, volume])

    df = pd.DataFrame(all_data, columns=['Token_number', 'Date', 'Open', 'Close', 'Volume'])


    # Convert datatypes
    df['Token_number'] = df['Token_number'].astype(int)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Open'] = df['Open'].astype(float)
    df['Close'] = df['Close'].astype(float)
    df['Volume'] = df['Volume'].astype(int)

    # ✅ Save to CSV
     #-----shape should have 1553 companies data

    df.to_csv(text_file_name, sep='\t', index=False)

    print(f"Data saved as {text_file_name} ")
    print(f'Total items :{df.shape[0]}' )
    

import pandas as pd
import pickle
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def all_company_data_pkl_parallel(company_token_csv_path, start_date, end_date, data_frequency="ONE_DAY"):
    company_counter = 0
    pkl_file_name = f"assest/data_pkl/{start_date[:10].replace('-', '_')}_{end_date[:10].replace('-', '_')}_1.pkl"
    smart_api_handler = SmartAPIHandler()
    df = pd.read_csv(company_token_csv_path)
    tokens = df['Token'][:500]
    company_data = {}

    # Authenticate
    if not smart_api_handler.authenticate()[0]:
        print("Authentication failed.")
        return None

    # Local rate limiter and lock
    rate_limit = threading.Semaphore(3)
    lock = threading.Lock()

    def fetch_data(company_token, retries=3  ):
        
        attempt = 0
        data = None
        while attempt < retries:
            with rate_limit:
                time.sleep(2)  # Max 3 requests per second
                try:
                    data = smart_api_handler.fetch_historical_data(
                        "NSE", str(company_token), data_frequency, start_date, end_date
                    )
                    if data:
                        with lock:
                            company_name = df[df['Token'] == company_token]['CompanyName'].values[0]
                            print(len(data), company_name )
                            
                        return company_token, data
                except Exception as e:
                    print(f"Error fetching data for token {company_token} on attempt {attempt + 1}: {e}")
            attempt += 1
            time.sleep(1)  # Small delay before retry
        print(f"Failed to fetch data for token {company_token} after {retries} attempts.")
        return company_token, None

    # Parallel execution
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(fetch_data, token): token for token in tokens}
        for future in as_completed(futures):
            token, data = future.result()
            company_data[token] = data

    # Save to pickle
    with open(pkl_file_name, 'wb') as f:
        pickle.dump(company_data, f)

    print(f'Data Saved As {pkl_file_name}')
    return pkl_file_name


company_token_csv_path = 'assest\company_token.csv'
start_date = "2025-04-01 00:00"
end_date = "2025-06-15 00:00"
# dictionary_file_name_pkl  = pkl_file_name




pickel_file_path1  = all_company_data_pkl(company_token_csv_path , start_date=start_date , end_date=end_date)
if pickel_file_path1:
    save_txt_file(dictionary_file_name_pkl=pickel_file_path1)

