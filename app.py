from flask import Flask, render_template
import requests
import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
if not NEWS_API_KEY:
    raise RuntimeError("Missing NEWS_API_KEY")

app = Flask(__name__)


@app.route("/")
def home():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "q": "business",
        "apiKey": NEWS_API_KEY
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    articles = data.get("articles", [])

    return render_template("index.html", our_articles=articles)


if __name__ == "__main__":
    app.run(debug=True)
