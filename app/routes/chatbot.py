from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required
from app.utils.ai_chatbot import get_ai_reply, check_ollama_health

chatbot_bp = Blueprint("chatbot", __name__)

@chatbot_bp.route("/chatbot", methods=["GET"])
@login_required
def chatbot_page():
    return render_template("hostel/chatbot.html")

@chatbot_bp.route("/chatbot/message", methods=["POST"])
@login_required
def chatbot_message():
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"reply": "❌ Invalid request"}), 400

    user_msg = data["message"].strip()

    if not user_msg:
        return jsonify({"reply": "❌ Please enter a message"}), 400

    try:
        # Check Ollama health first
        if not check_ollama_health():
            return jsonify({
                "reply": """❌ OLLAMA IS NOT RUNNING

Please start Ollama in TWO terminals:

Terminal 1: cmd /k "ollama serve"
Terminal 2: cmd /k "ollama run dolphin-llama3"

Then refresh this page and try again."""
            }), 503

        reply = get_ai_reply(user_msg)

        # Ensure we always return a valid response
        if not reply or reply.isspace():
            reply = "Sorry, I couldn't generate a response. Please try again."

    except Exception as e:
        print(f"[CHATBOT ROUTE] Error: {type(e).__name__}: {str(e)}")
        reply = f"❌ An error occurred: {str(e)}"

    return jsonify({"reply": reply}), 200
