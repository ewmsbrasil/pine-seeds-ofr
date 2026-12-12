import os
import pandas as pd

os.makedirs("data", exist_ok=True)

# 1. Baixa dados oficiais do OFR
base_ofr = "https://financialresearch.gov"
caminho_ofr = "/financial-stress-index/data/fsi.csv"
df = pd.read_csv(base_ofr + caminho_ofr)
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

# 2. Baixa S&P 500 oficial direto do Federal Reserve (FRED)
base_fred = "https://stlouisfed.org"
caminho_sp = "/graph/fredgraph.csv?id=SP500"
sp = pd.read_csv(base_fred + caminho_sp)
sp.columns = ['Date', 'Close']
sp['Close'] = pd.to_numeric(sp['Close'], errors='coerce')
sp = sp.dropna(subset=['Close'])
sp['Date'] = pd.to_datetime(sp['Date']).dt.strftime('%Y%m%dT')
sp = sp.sort_values('Date')

pd.DataFrame({
    'date': sp['Date'],
    'open': sp['Close'].round(2),
    'high': sp['Close'].round(2),
    'low': sp['Close'].round(2),
    'close': sp['Close'].round(2),
    'volume': 0
}).to_csv("data/SP500.csv", index=False, header=False)
