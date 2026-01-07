USERS = {
    "admin": {
        "password": "admin123",
        "role": "admin"
    },
    "analyst": {
        "password": "analyst123",
        "role": "analyst"
    }
}

def authenticate(username, password):
    user = USERS.get(username)
    if user and user["password"] == password:
        return user["role"]
    return None
