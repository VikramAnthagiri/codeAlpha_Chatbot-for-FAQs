from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

with open("faqs.json", "r") as file:
    faq_data = json.load(file)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"].lower().strip()

    response = faq_data.get(
        user_message,
        "Sorry, I don't have an answer for that question."
    )

    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)