from fastapi import FastAPI, Depends, HTTPException, status

from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from pydantic import BaseModel

from jose import jwt

from passlib.context import CryptContext

from datetime import datetime, timedelta, timezone

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

crypt = CryptContext(schemes=["bcrypt"])

ACCESS_TOKEN_DURATION = 1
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
        "password" : "$2a$12$krcBFGzwb7wRjyIZZIebF.ipyxDEsMamv.xChhgHzMCjpYF3zp0P2"
    },
    
    "gomera1717": {
        "username": "gomera1717",
        "full_name": "Angel Gomera",
        "age" : 25,
        "disabled": True,
        "password" : "$2a$12$UAJ7Tak/4pZPlMEmMENnVeosddMLY17rwkmMFRdSO.M3G1lRFsi8."
    }
}

def search_user_db(username: str):
    if username in users_db:
        user_dict = users_db[username] 
        return UserDB(**user_dict)

async def current_user(token : str = Depends(oauth2_scheme)):
    user = search_user_db(token)
    
    if not user:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED, 
            detail = "Credenciales de autenticacion invalidas"
        )
    
    if user.disabled:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "El usuario esta inactivo"
        )
    return user

@app.post("/login", status_code= status.HTTP_201_CREATED)
async def login(form : OAuth2PasswordRequestForm = Depends()):
    userdb = users_db.get(form.username)
    
    if not userdb:
        raise HTTPException(
            status_code = 404, 
            detail = "El usuario no es correcto."
        )
    
    user = search_user_db(form.username)
    
    if not crypt.verify(form.password, user.password):
        raise HTTPException(
            status_code = 404, 
            detail = "La contraseña es incorrecta."
        )
    
    expira = datetime.now() + timedelta(minutes= ACCESS_TOKEN_DURATION)
    
    token = {"Sub": user.username,
                "Exp": expira}

    return {"access_token" : token,
            "token_type" : "bearer"
        }
    
@app.get("/user/me", response_model= User)
async def me(user : User = Depends(current_user)):
    return user