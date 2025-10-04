import yfinance as yf

# 銘柄コード（例：トヨタ自動車は 7203.T）
ticker = yf.Ticker("7203.T")

# 最新の株価（終値）を取得
price = ticker.history(period="1d")["Close"].iloc[-1]
print(f"現在の株価: {price:.2f} 円")
