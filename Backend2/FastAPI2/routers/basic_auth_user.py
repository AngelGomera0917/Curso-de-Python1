from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def datos():
    return "Hola Mi Mundo"