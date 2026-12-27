from fastapi import FastAPI

from fastapi.staticfiles import StaticFiles # Importamos el módulo staticfiles para servir archivos estáticos.

from routers import products, users1, basic_auth_user, jwt_auth

app = FastAPI()

app.include_router(products.router)
app.include_router(users1.router)
app.mount("/static", StaticFiles(directory="static"), name="statico")
app.include_router(basic_auth_user.router)
app.include_router(jwt_auth.router)


@app.get("/")
async def darli():
    return {"message" : "Darli - Bienvenida a mi API con FastAPI"}

@app.get("/url")
async def ruta():
    return {"message" : "https://fastapi.tiangolo.com/es/tutorial"}
