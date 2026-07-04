import yfinance as yf
from flask import Flask , redirect , render_template , request , jsonify
import pandas as pd

app=Flask(__name__ , template_folder='templates')

@app.route("/")
def index():
    return render_template('index.html')

@app.route('/get_data')
def get_Data():
    ticker = request.json()['ticker']
    data = yf.Ticker(ticker).history(period='1y')
    print(pd.DataFrame(data))
    #return jsonify({'current' : data.iloc[-1].Close,'openPrice' : data.iloc[-1].Open})
    return render_template('index.html',context=data)
    
    
if __name__ == "__main__":
    app.run(debug=True)