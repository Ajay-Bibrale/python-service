import requests
from ocr import extract_text
from flask import Flask, request, jsonify
from kyc import extract_aadhaar, extract_pan

app = Flask(__name__)

@app.route('/verify', methods=['POST'])
def verify():
    file = request.files.get('aadhaar')

    file_path = "aadhaar.jpg"
    file.save(file_path)

    # OCR
    text = extract_text(file_path)

    # Extract data
    aadhaar = extract_aadhaar(text)
    pan = extract_pan(text)

    # Prepare data for Java
    data = {
        "name": "Ajay",
        "aadhaar": aadhaar,
        "pan": pan,
        "deposit": 5000
    }

    try:
        response = requests.post("http://localhost:8080/api/create-account", json=data)
        java_response = response.json()
    except:
        java_response = "Java server not running"

    return jsonify({
        "aadhaar": aadhaar,
        "pan": pan,
        "java_response": java_response
    })
if __name__ == '__main__':
    app.run(debug=True)