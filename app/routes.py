from flask import Blueprint, render_template, request, jsonify, current_app
from flask_cors import cross_origin

# Import du prétraitement
from app.backend.preprocessing.text_cleaner import clean_text

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return render_template("index.html")

@bp.route("/chat", methods=["POST"])
@cross_origin()
def chat():
    user_message = request.json.get("message")

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    # 🔹 Étape prétraitement
    cleaned_message = clean_text(user_message)
    print(f"[DEBUG] Original: {user_message}")
    print(f"[DEBUG] Cleaned : {cleaned_message}")
    # 🔹 Ensuite on passe au moteur RAG
    response = current_app.rag_engine.query(cleaned_message)

    #return jsonify({"response": response})
    return jsonify({"answer": response})



