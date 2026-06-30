# Later this will become database logic

users = {}

def get_user(email: str):
    return users.get(email)

def create_user(email: str, hashed_password: str):
    users[email] = {
        "email": email,
        "password": hashed_password
    }
