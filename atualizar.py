import os
import pandas as pd

os.makedirs("data", exist_ok=True)
base = "https://financialresearch.gov"
caminho = "/financial-stress-index/data/fsi.csv"
df = pd.read_csv(base + caminho)

df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y%m%dT')
df = df.sort_values('Date')

cols = {
    'OFR FSI': 'OFR_FSI',
    'Credit': 'OFR_CREDIT',
    'Equity valuation': 'OFR_EQUITY',
    'Safe assets': 'OFR_SAFE',
    'Funding': 'OFR_FUNDING',
    'Volatility': 'OFR_VOLATILITY',
    'United States': 'OFR_US',
    'Other advanced economies': 'OFR_ADVANCED',
    'Emerging markets': 'OFR_EM'
}

for col, ticker in cols.items():
    val = df[col].ffill().fillna(0).round(4)
    pd.DataFrame({
        'date': df['Date'], 'open': val, 'high': val, 'low': val, 'close': val, 'volume': 0
    }).to_csv(f"data/{ticker}.csv", index=False, header=False)
