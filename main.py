from flask import Flask, jsonify, request
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)
CORS(app)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    min_price = request.args.get('min', '')
    max_price = request.args.get('max', '')
    
    try:
        url = f"https://es.wallapop.com/app/search?keywords={query}"
        if min_price:
            url += f"&min_sale_price={min_price}"
        if max_price:
            url += f"&max_sale_price={max_price}"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers)
        return jsonify({"url": url, "status": "ok"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
