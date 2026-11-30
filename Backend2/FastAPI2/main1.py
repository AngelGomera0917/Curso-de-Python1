from fastapi import FastAPI, APIRouter

from routers import products, users1

router = APIRouter()

router.include_router(products.router)
router.include_router(users1.router)

@router.get("/")
async def darli():
    return {"message" : "Darli - Bienvenida a mi API con FastAPI"}

@router.get("/url")
async def ruta():
    return {"message" : "https://fastapi.tiangolo.com/es/tutorial"}
