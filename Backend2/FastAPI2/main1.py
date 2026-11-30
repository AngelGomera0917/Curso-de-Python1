from fastapi import FastAPI

from routers import products, users1

app = FastAPI()

app.include_router(products.router)
app.include_router(users1.router)

@app.get("/")
async def darli():
    return {"message" : "Darli - Bienvenida a mi API con FastAPI"}

@app.get("/url")
async def ruta():
    return {"message" : "https://fastapi.tiangolo.com/es/tutorial"}
