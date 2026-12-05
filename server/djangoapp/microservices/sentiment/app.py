from flask import Flask, jsonify
from nltk.sentiment.vader import SentimentIntensityAnalyzer

app = Flask(__name__)

analyzer = SentimentIntensityAnalyzer(
    lexicon_file="vader_lexicon.zip/vader_lexicon/vader_lexicon.txt"
)

@app.route("/")
def home():
    return jsonify({"status": "Sentiment analyzer running"})

@app.route("/analyze/<path:text>", methods=["GET"])
def analyze(text):
    scores = analyzer.polarity_scores(text)

    if scores["compound"] >= 0.05:
        sentiment = "positive"
    elif scores["compound"] <= -0.05:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return jsonify({"sentiment": sentiment})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)
