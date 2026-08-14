from flask import Blueprint, request, jsonify
from services import user_service

user_controller = Blueprint("user_controller", __name__)

@user_controller.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    if data is None:
        return jsonify({
            "erro": "O corpo da requisição não pode estar vazio!"
        }), 400

    required_fields = ["name", "email"]

    missing_fields = [
        field for field in required_fields
        if field not in data
    ]

    if missing_fields:
        return jsonify({
            "erro": "Campos obrigatorios ausentes",
            "campos": missing_fields
        }), 400

    user_service.create_user(data)

    return jsonify({
        "data": "Sucesso ao criar o usuário"
    }), 201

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

@user_controller.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = user_service.get_user_by_id(user_id)

    if user is None:
        return jsonify({
            "erro": "Usuário não encontrado"
        }), 404

    user_service.delete_user(user_id)

    return jsonify({
        "OK": "Usuário deletado"
    }), 200