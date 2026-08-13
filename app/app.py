from flask import Flask, request, jsonify
from middleware.json_middleware import validate_json_request
from controllers.user_controller import user_controller

app = Flask(__name__)

app.before_request(validate_json_request)

app.register_blueprint(user_controller)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

