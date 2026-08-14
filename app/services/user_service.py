from repositories import user_repository

def create_user(data):
    name = data["name"]
    email = data["email"]

    return user_repository.create_user(name,email)

def get_users_list():
    return user_repository.get_users_list()

def get_user_by_id(user_id):
    user = user_repository.get_user_by_id(user_id)

    if user is None:
        return None

    return user

def update_user(user_id, data):
    return user_repository.update_user(user_id, data)

def delete_user(user_id):
    return user_repository.delete_user(user_id)