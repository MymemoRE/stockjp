from flask import Flask, render_template
import csv
import yfinance as yf

app = Flask(__name__)

@app.route('/')
def index():
    # 上の表：企業一覧
    companies = []
    with open('data.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            code = row['code'].strip()
            if code:
                try:
                    price = yf.Ticker(code).history(period="1d")["Close"].iloc[-1]
                    row['price'] = f"{price:.2f}"
                except Exception:
                    row['price'] = "取得失敗"
            companies.append(row)

    # 下の表：取引履歴
    trades = []
    with open('trade.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            trades.append(row)

    return render_template('index.html', companies=companies, trades=trades)

if __name__ == '__main__':
    app.run(debug=True)