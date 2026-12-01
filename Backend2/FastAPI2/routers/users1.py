from fastapi import APIRouter, staticfiles

from fastapi import HTTPException, status

from pydantic import BaseModel, Field

# Creando una instancia de la aplicación FastAPI
router = APIRouter(prefix="/users",
                    tags=["Usuarios"])

# Entidad users_json que devuelve una lista de diccionarios con información de usuarios.
class User(BaseModel):
    id: int
    name: str = Field(min_length=2, max_length=120) # Esto asegura que el nombre tenga al menos 2 caracteres y un máximo de 120 caracteres.
    surname: str = Field(min_length=2, max_length=120) # Esto asegura que el apellido tenga al menos 2 caracteres y un máximo de 120 caracteres.
    age: int
    country: str = Field(min_length=2, max_length=120)


users_data = [User(id = 1, name = "Darli Mariela", surname = "Gomera", age = 30, country = "EE.UU"),
            User(id = 2, name = "Juan", surname = "Perez", age = 25, country = "R.D"),
            User(id = 3, name = "Maria", surname = "Lopez", age = 28, country = "Chile")
        ]  

@router.get("/json")
async def users_json():
    return [{"name" : "Darli Mariela", "surname" : "Gomera", "Edad" : 30, "Pais" : "EEUU"},
            {"name" : "Juan", "surname" : "Perez", "Edad" : 25, "Pais" : "RD"},
            {"name" : "Maria", "surname" : "Lopez", "Edad" : 28, "Pais" : "Chile"}]

@router.get("/")
async def users():
    return users_data

@router.get("/path/{id_one}")
async def user_one(id_one: int):
    # Filtramos la lista de usuarios para encontrar el usuario con el id especificado.
    user_list = filter(lambda user: user.id == id_one , users_data) 
    # Retornamos la lista de usuarios filtrada, que debería contener solo el usuario con el id especificado.
    try:
        return list(user_list)[0]
    except:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Usuario no encontrado") 
    
    
@router.get("/query/")
async def user_one(id: int):
    # Filtramos la lista de usuarios para encontrar el usuario con el id especificado.
    user_list = filter(lambda user: user.id == id , users_data) 
    # Retornamos la lista de usuarios filtrada, que debería contener solo el usuario con el id especificado.
    try:
        return list(user_list)[0]
    except:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Usuario no encontrado") 

# Post

@router.post("/post", response_model = User ,status_code=status.HTTP_201_CREATED)
async def user_post(user: User): 

    for existing_users in users_data:
        if existing_users.id == user.id:
            raise HTTPException(status_code= 404, detail="Usuario con el mismo ID ya existe")
        
        elif user.age <= 0:
            raise HTTPException(status_code = status.HTTP_422_UNPROCESSABLE_ENTITY, detail = "La edad debe ser mayor a 0") 
        
    # Agregamos el nuevo usuario a la lista de usuarios.
    users_data.append(user)
    return user


# Put

@router.put("/put", response_model = User)
async def user_put(user: User):
    
    for inde, update in enumerate(users_data):
        if update.id == user.id:
            users_data[inde] = user
            return user
        
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Usuario no encontrado") 

# delete

@router.delete("/delete/{id}")
async def user_delete(id: int):
    
    for eliminar in users_data:
        if eliminar.id == id: 
            users_data.remove(eliminar)
            return {"Usuario eliminado ✅": eliminar}
        
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Usuario no encontrado") 