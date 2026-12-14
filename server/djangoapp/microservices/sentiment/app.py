from flask import Flask, request, jsonify
app = Flask(__name__)
POSITIVE = {"good","great","fantastic","excellent","love","helpful","friendly","smooth","wonderful"}
NEGATIVE = {"bad","poor","terrible","hate","awful","slow","rude","disappointing"}
@app.get("/health")
def health(): return jsonify(status="ok", service="sentiment-analyzer")
@app.post("/analyze")
def analyze():
    text = str((request.get_json(silent=True) or {}).get("text", ""))
    words = set(text.lower().replace(".", " ").replace(",", " ").split())
    score = len(words & POSITIVE) - len(words & NEGATIVE)
    sentiment = "positive" if score > 0 else "negative" if score < 0 else "neutral"
    return jsonify(text=text, sentiment=sentiment, score=score)
@app.get("/analyze/<path:text>")
def analyze_path(text):
    words=set(text.lower().split()); score=len(words & POSITIVE)-len(words & NEGATIVE)
    return jsonify(text=text, sentiment="positive" if score>0 else "negative" if score<0 else "neutral", score=score)
if __name__ == "__main__": app.run(host="0.0.0.0", port=int(__import__("os").getenv("PORT",5002)))
