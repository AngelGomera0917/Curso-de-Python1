from fastapi import FastAPI, Depends, HTTPException, status

from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from pydantic import BaseModel

from jose import jwt

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

class User(BaseModel):
    username: str 
    full_name: str
    age: int 
    disabled: bool
    
class UserDB(User):
    password: str 
    
users_db = {
    "darli0917": {
        "username": "darli0917",
        "full_name": "Darli Mariela",
        "age" : 22,
        "disabled": False,
        "password" : "123456"
    },
    
    "gomera1717": {
        "username": "gomera1717",
        "full_name": "Angel Gomera",
        "age" : 25,
        "disabled": True,
        "password" : "654321"
    }
}