from flask import Flask, render_template, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

ASSETS = ["ETHUSDT","HYPEUSDT","XRPUSDT","AAVEUSDT","TAOUSDT",
          "SOLUSDT","LINKUSDT","KITEUSDT","DOGEUSDT","PAXGUSDT"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/ticker")
def ticker():
    results = {}
    try:
        r = requests.get("https://api.binance.com/api/v3/ticker/24hr", timeout=5)
        data = r.json()
        for item in data:
            if item["symbol"] in ASSETS:
                results[item["symbol"]] = {
                    "price":  float(item["lastPrice"]),
                    "change": float(item["priceChangePercent"]),
                    "volume": float(item["quoteVolume"]),
                }
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    return jsonify(results)

@app.route("/api/funding")
def funding():
    results = {}
    try:
        r = requests.get("https://fapi.binance.com/fapi/v1/premiumIndex", timeout=5)
        data = r.json()
        for item in data:
            if item["symbol"] in ASSETS:
                results[item["symbol"]] = round(float(item["lastFundingRate"]) * 100, 5)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    return jsonify(results)

@app.route("/api/candles/<symbol>")
def candles(symbol):
    if symbol not in ASSETS:
        return jsonify({"error": "symbol not allowed"}), 400
    try:
        r = requests.get(
            f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1h&limit=48",
            timeout=5
        )
        data = r.json()
        candles = [{"t":k[0],"o":float(k[1]),"h":float(k[2]),"l":float(k[3]),"c":float(k[4]),"v":float(k[5])} for k in data]
        return jsonify(candles)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/feargreed")
def feargreed():
    try:
        r = requests.get("https://api.alternative.me/fng/?limit=1", timeout=5)
        d = r.json()
        return jsonify({"value": d["data"][0]["value"], "label": d["data"][0]["value_classification"]})
    except:
        return jsonify({"value": "?", "label": "N/A"})

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
