from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Simple symptom → disease mapping
disease_data = {
    "fever": "Possible disease: Flu or Viral Infection",
    "cough": "Possible disease: Cold or Respiratory Infection",
    "headache": "Possible disease: Migraine or Stress",
    "fatigue": "Possible disease: Weakness or Viral Infection",
    "sore throat": "Possible disease: Throat Infection"
}

@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data["message"].lower()

    response = "Sorry, I couldn't understand the symptom."

    for symptom in disease_data:
        if symptom in user_message:
            response = disease_data[symptom]

    return jsonify({"reply": response})


if __name__ == "__main__":
    app.run(debug=True)