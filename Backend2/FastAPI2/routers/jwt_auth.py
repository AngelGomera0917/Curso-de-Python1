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

def search_user_db(username: str):
    if username in users_db:
        user_dict = users_db[username] 
        return UserDB(**user_dict)

@app.post("/login", status_code= status.HTTP_201_CREATED)
async def login(form : OAuth2PasswordRequestForm = Depends()):
    userdb = users_db.get(form.username)
    
    if not userdb:
        raise HTTPException(
            status_code = 404, 
            detail = "El usuario no es correcto."
        )
    
    user = search_user_db(form.username)
    
    if form.password != user.password:
        raise HTTPException(
            status_code = 404, 
            detail = "La contraseña es incorrecta."
        )

    return {"access_token" : user.username,
            "token_type" : "bearer"
        }