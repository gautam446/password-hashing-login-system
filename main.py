from fastapi import FastAPI
from pydantic import BaseModel
from passlib.context import CryptContext

app = FastAPI()

pwd = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

database = []


class User(BaseModel):
    username: str
    password: str


@app.post("/register")
def register(user: User):

    hashed_password = pwd.hash(
        user.password
    )

    database.append(
        {
            "username": user.username,
            "password": hashed_password
        }
    )

    return {
        "message": "User Registered"
    }


@app.post("/login")
def login(user: User):

    for data in database:

        if data["username"] == user.username:

            if pwd.verify(
                user.password,
                data["password"]
            ):

                return {
                    "message": "Login Successful"
                }

    return {
        "message": "Invalid Credentials"
    }