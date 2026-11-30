from fastapi import APIRouter

router = APIRouter()

productos = ["0 - Camaron", "1 - Tostones", "2 - Papas fritas", "3 - Sopa francesa", "4 - Mofongo"]

@router.get("/products")
async def products():
    return productos

@router.get("/products/{id}")
async def products(id : int):
    return productos[id]