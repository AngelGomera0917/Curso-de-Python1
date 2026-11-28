from fastapi import FastAPI

from pydantic import BaseModel

appc = FastAPI() # App creada

class UserC(BaseModel):
    id: int
    Name: str
    Surname: str
    Age: int
    Country: str

datos = [UserC (id = 1, Name = "Angel Antonio", Surname = "Gomera", Age = 25, Country = "RD"),
        UserC (id = 2, Name = "Darli Mariela", Surname = "Diaz Gomera", Age = 22, Country = "EE.UU"),
        UserC (id = 3, Name = "Dayelin", Surname = "Gonzales", Age = 18, Country = "Puerto Rico")
    ]


# Todos los usuarios
@appc.get("/users")
async def usuarios():
    return datos

# Path

@appc.get("/user/{ID}")
async def user_path(ID: int):
    crear = filter(lambda userid : userid.id == ID, datos)
    
    try:
        return list(crear)[0]
    
    except:
        return {"Error 404 ❌" : "Usuario no encontrado"}

# Query
@appc.get("/user/")
async def user_Query(ID: int):
    crear = filter(lambda user : user.id == ID, datos)
    
    try:
        return list(crear)[0]
    
    except:
        return {"Error 404 ❌" : "Usuario no encontrado"}