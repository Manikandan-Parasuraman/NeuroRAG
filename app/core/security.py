from jose import jwt

SECRET = "secret"
ALGO = "HS256"


def create_token(data: dict):
    return jwt.encode(data, SECRET, algorithm=ALGO)