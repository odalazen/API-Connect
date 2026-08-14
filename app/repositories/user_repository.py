users = []

next_user_id = 1

def generate_user_id():
    global next_user_id

    user_id = next_user_id
    next_user_id += 1
    return user_id

def create_user(name, email):
    user = {
        "id": generate_user_id(),
        "name": name,
        "email": email
    }

    users.append(user)
    return user

def get_users_list():
    return users

def get_user_by_id(user_id):
    for user in users:
        if user["id"] == user_id:
            return user

    return None

def update_user(user_id, data):
    for user in users:
        if user["id"] == user_id:

            if "name" in data:
                user["name"] = data["name"]

            if "email" in data:
                user["email"] = data["email"]

            return user

    return None

def delete_user(user_id):
    for index, user in enumerate(users):
        if user["id"] == user_id:
            return users.pop(index)

        return None