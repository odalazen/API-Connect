from flask import Blueprint, request, jsonify
from services import user_service

user_controller = Blueprint("user_controller", __name__)

@user_controller.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    user = user_service.create_user(data)

    return jsonify(data), 201

@user_controller.route("/users", methods=["GET"])
def users_list():
    users = user_service.get_users_list()
    print(users)
    print(type(users))
    return jsonify(users), 200

@user_controller.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = user_service.get_user_by_id(user_id)

    if user is None:
        return jsonify({
            "error": "Usuário não encontrado"
        }), 404

    return jsonify(user), 200

@user_controller.route("/users/<int:user_id>", methods=["PATCH"])
def update_data(user_id):
    data = request.get_json()
    
    user = user_service.update_user(user_id, data)

    if user is None:
        return jsonify({
            "error": "Usuário não encontrado"
        }), 404

    return jsonify(user), 200