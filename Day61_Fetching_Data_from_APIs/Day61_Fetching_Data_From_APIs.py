import requests
import pandas as pd

def fetch_stock_data(ticker, api_key):
    # 1. Define the Endpoint and Parameters
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={ticker}&apikey={api_key}"
    
    # 2. Make the Request
    print(f"Fetching data for {ticker}...")
    response = requests.get(url)
    
    # 3. Check for successful connection (Status Code 200)
    if response.status_code == 200:
        # 4. Parse the JSON data
        raw_data = response.json()
        
        # 5. Extract the relevant dictionary (Time Series Data)
        time_series = raw_data.get('Time Series (Daily)', {})
        
        # 6. Convert to a Pandas DataFrame and format
        df = pd.DataFrame.from_dict(time_series, orient='index')
        df.columns = ['Open', 'High', 'Low', 'Close', 'Volume']
        df.index = pd.to_datetime(df.index)
        df = df.astype(float)
        
        return df.sort_index()
    else:
        print("Error fetching data")
        return None

# --- Execution ---
# Replace 'DEMO' with your actual Alpha Vantage API key
MY_API_KEY = "DEMO" 
reliance_data = fetch_stock_data("RELIANCE.BSE", MY_API_KEY)

if reliance_data is not None:
    print("\nSuccessfully loaded API Data:")
    print(reliance_data.head())