from fastapi import APIRouter, Depends, HTTPException, status

from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from pydantic import BaseModel

from passlib.context import CryptContext

from datetime import datetime, timedelta, timezone

from jose import jwt, JWTError

from jose.exceptions import ExpiredSignatureError

router = APIRouter(prefix="/jwt", tags=["Autenticacion JWT"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

crypt = CryptContext(schemes=["bcrypt"])

ALGORITHM = "HS256"

ACCESS_TOKEN_DURATION = 1

Secret = "jkasdbcjkdsbcjksdbcjksbvchsfdghjgdvchjsdbvchjsvfdgde"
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

def search_user(username: str):
    if username in users_db:
        user_dict = users_db[username] 
        return User(**user_dict)
    
async def auth_user(token : str = Depends(oauth2_scheme)):
    
    try:
        username = jwt.decode(token, Secret, algorithms=[ALGORITHM]).get("sub")
        if username is None:
            raise HTTPException(
                status_code = status.HTTP_401_UNAUTHORIZED, 
                detail = "Credenciales de autenticacion invalidas"
            )
            
    except ExpiredSignatureError: # Captura el error específico de token expirado.
        # I el token ya expiro, se devuelve un error 401 (no autorizado)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail = " El Token ha expirado ❌ "
    )
    except JWTError:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED, 
            detail = "Credenciales de autenticacion invalidas"
        )
    
    return search_user(username)

async def current_user(user : User = Depends(auth_user)):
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

    if not crypt.verify(form.password, user.password):
        raise HTTPException(
            status_code = 404, 
            detail = "La contraseña es incorrecta."
        )
    
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_DURATION)

    token = {
        "sub" : user.username,
        "exp" : expire
    }

    return {"access_token" : jwt.encode(token, Secret, algorithm=ALGORITHM),
            "token_type" : "bearer"
        }

@router.get("/user/me")
async def me(user : User = Depends(current_user)):
    return user