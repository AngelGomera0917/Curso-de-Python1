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
        UserC (id = 3, Name = "Dayelin", Surname = "Gonzalez", Age = 18, Country = "Puerto Rico")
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


# Post - Agregar valores

@appc.post("/user") 
async def user_post(user : UserC):
    
    for existe in datos:
        if existe.id == user.id:
            return {"Error ❌" : "Ya existe un usuario con este ID"}
        
        elif existe.Name == user.Name:
            return {"Error ❌" : "Ya existe un usuario con este Nombre"}
        
        elif existe.Surname == user.Surname:
            return {"Error ❌" : "Ya existe un usuario con este Apellido"}
        
        elif user.Age <= 0:
            return {"Error ❌" : "La edad debe ser mayor a Cero(0)"}
    
    datos.append(user)
    return {"Ususario agregado ✅": user }



# Put - Actualizar valores
@appc.put("/user") 
async def user_put(user : UserC):
    
    for indice, change in enumerate(datos): 
        if change.id == user.id:
            datos[indice] = user
            return {"Usuario actualizado ✅" : user}
        
    return {"Error ❌" : "Usuario no encontrado para ser actualizado."}


# Delete - Eliminar usuario
@appc.delete("/user/{ID}") 
async def user_delete(ID : int):
    
    for change in datos: 
        if change.id == ID:
            datos.remove(change)
            return {"Usuario eliminado ✅" : change}
        
    return {"Error ❌" : "Usuario no encontrado para ser eliminado."}