from flask import request, jsonify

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