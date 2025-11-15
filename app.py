from flask import Flask, render_template, request, redirect, url_for, flash
from requests_oauthlib import OAuth1
import requests

app = Flask(__name__)

CONSUMER_KEY = "2d04c934805e4221ab04e83a19807a92"
CONSUMER_SECRET = "c1adcb3477644ad48296863a9e23a72d"

BASE_URL = "https://platform.fatsecret.com/rest/server.api"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/buscar", methods=["POST"])
def buscar():
    termino = request.form["termino"]

    auth = OAuth1(CONSUMER_KEY, CONSUMER_SECRET)

    params = {
        "method": "foods.search",
        "search_expression": termino,
        "format": "json"
    }

    response = requests.get(BASE_URL, params=params, auth=auth)
    data = response.json()

    foods = data.get("foods", {}).get("food", [])

    return render_template("resultado.html", foods=foods, termino=termino)


if __name__ == "__main__":
    app.run(debug=True)