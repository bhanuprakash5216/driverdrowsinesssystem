from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/save_location', methods=['POST'])
def save_location():
    data = request.json

    with open("location.txt", "w") as f:
        f.write(f"{data['lat']},{data['lng']}")

    print("Saved:", data)

    return "Saved"

app.run(port=5000)