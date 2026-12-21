from fastapi import APIRouter, Depends, HTTPException, status

from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from pydantic import BaseModel, Field

router = APIRouter(prefix="/Auth", tags=["Autenticacion"])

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
    
def search_user(username: str):
    if username in users_db:
        user_dict = users_db[username] 
        return User(**user_dict)

async def current_user(token : str = Depends(oauth2_scheme)):
    user = search_user(token)
    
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


@router.post("/login", status_code= status.HTTP_201_CREATED)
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

@router.get("/user/me", response_model= User)
async def me(user : User = Depends(current_user)):
    return user