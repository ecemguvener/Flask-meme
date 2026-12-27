import os
from flask import Flask, render_template
import requests
import json 

app = Flask(__name__)

def get_meme():
    url = "https://meme-api.com/gimme"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    data = r.json()

    meme_pic = data["url"]
    reddit = data["subreddit"]
    return meme_pic, reddit

@app.route("/") 

def index():
    meme_pic, reddit = get_meme()
    return render_template("memeindex.html", meme_pic = meme_pic, reddit = reddit)

if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5001"))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    app.run(host=host, port=port, debug=debug)

