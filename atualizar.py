import os
import pandas as pd
import yfinance as yf

os.makedirs("data", exist_ok=True)

# 1. Baixa dados oficiais do OFR (desde 2000)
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

# 2. Baixa S&P 500 (^GSPC) desde 01/01/2000 até hoje
sp = yf.download("^GSPC", start="2000-01-01", progress=False)
if isinstance(sp.columns, pd.MultiIndex):
    sp.columns = sp.columns.get_level_values(0)

sp = sp.reset_index()
sp['Date'] = pd.to_datetime(sp['Date']).dt.strftime('%Y%m%dT')
sp = sp.sort_values('Date')

pd.DataFrame({
    'date': sp['Date'],
    'open': sp['Open'].round(2),
    'high': sp['High'].round(2),
    'low': sp['Low'].round(2),
    'close': sp['Close'].round(2),
    'volume': 0
}).to_csv("data/SP500.csv", index=False, header=False)
