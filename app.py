from flask import Flask, render_template, request, jsonify
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

# Load FAQ data
with open("faq.json", "r", encoding="utf-8") as f:
    faq_data = json.load(f)

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def ask_gemini(user_input):
    """Ask Gemini, with FAQ context for better answers"""
    faq_context = "\n".join(
        [f"Q: {faq['question']} A: {faq['answer']}" for faq in faq_data]
    )

    prompt = f"""
You are Iron Lady's friendly assistant. Use the FAQ below as context if relevant, 
but answer ANY question asked by the user in a clear and friendly way.

FAQ:
{faq_context}

User: {user_input}
Answer:
"""
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")  # fast & good
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error fetching response: {e}"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_message = request.json.get("message", "")
    answer = ask_gemini(user_message)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
