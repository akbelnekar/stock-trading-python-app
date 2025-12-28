import requests
import os
import csv
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
LIMIT = 1000

url = f'https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'
response = requests.get(url)
tickers = []

data = response.json()
for ticker in data['results']:
    tickers.append(ticker)
'''
while 'next_url' in data:
    print('requesting next page', data['next_url'])
    response = requests.get(data['next_url']+ f'&apiKey={POLYGON_API_KEY}')
    data = response.json()
    print(data)
    for ticker in data['results']:
        tickers.append(ticker)
'''
example_ticker = {'ticker': 'HFXI', 
'name': 'NYLI FTSE International Equity Currency Neutral ETF', 
'market': 'stocks', 'locale': 'us', 'primary_exchange': 'ARCX', 
'type': 'ETF', 
'active': True, 
'currency_name': 'usd', 
'cik': '0001415995', 
'composite_figi': 'BBG009NMJ5M0', 
'share_class_figi': 'BBG009NMJ5N9', 
'last_updated_utc': '2025-12-27T07:06:04.154903735Z'}

# write tickers to CSV with example_ticker schema
fieldnames = list(example_ticker.keys())
output_csv = 'ticker.csv'
with open(output_csv, mode='w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames = fieldnames)
    writer.writeheader()
    for t in tickers:
        row = {key:t.get(key, '') for key in fieldnames}
        writer.writerow(row)
print(f'Wrote {len(tickers)} rows to {output_csv}')