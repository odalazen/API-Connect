from flask import Flask, request, jsonify

app = Flask(__name__)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

def validate_json_request():
    if request.method in ["POST", "PUT", "PATCH"]:
        if not request.is_json:
            return jsonify({
                "error": "Content type deve ser application/json"
            }), 415

        try:
            request.get_json()
        except Exception:
            return jsonify({
                "error": "JSON inválido"
            }), 400

    return None

app.before_request(validate_json_request)