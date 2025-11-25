from flask import Flask, request, jsonify
import main

app = Flask(__name__)

# Register blueprints (import after app creation to avoid circular import)
from routes.web import web
app.register_blueprint(web)

@app.route("/generate", methods=["POST"])
def generate():
    """Generate AI response endpoint"""
    data = request.get_json()
    prompt = data.get("prompt", "")

    if not prompt:
        return jsonify({"error": "prompt tidak boleh kosong"}), 400

    result = main.generate_text(prompt)
    return jsonify({"prompt": prompt, "result": result})

@app.route("/score-answer", methods=["POST"])
def score_answer():
    """
    Score endpoint for CBT Voice - UNBIN
    Menerima: user_answer (dari voice-to-text), question
    Mengembalikan: score, feedback, analysis
    """
    data = request.get_json()
    user_answer = data.get("user_answer", "")
    question = data.get("question", "")
    
    if not user_answer or not question:
        return jsonify({"error": "user_answer dan question harus diisi"}), 400
    
    try:
        result = main.score_answer(user_answer, question)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "error": str(e),
            "score": 0
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)