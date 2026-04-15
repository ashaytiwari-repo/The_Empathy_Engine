from flask import Flask, render_template, request, jsonify
from emotion import detect_emotion
from voice import generate_audio

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    data = request.json
    text = data["text"]

    emotion, intensity = detect_emotion(text)

    
    audio_data = generate_audio(text, emotion, intensity)

    return jsonify({
        "emotion": emotion,
        "intensity": float(intensity),
        "audio_url": "/static/output.mp3",
        "speed": audio_data["speed"],
        "pitch": audio_data["pitch"],
        "volume": audio_data["volume"]
    })

if __name__ == "__main__":
    app.run(debug=True)