from fastapi import APIRouter

router = APIRouter(prefix="/products",
                    tags=["Produtos"])

productos = ["0 - Camaron", "1 - Tostones", "2 - Papas fritas", "3 - Sopa francesa", "4 - Mofongo"]

@router.get("/")
async def products():
    return productos

@router.get("/{id}")
async def products(id : int):
    return productos[id]