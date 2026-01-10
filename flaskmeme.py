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
    app.run(host="0.0.0.0", port=5001, debug=True)

