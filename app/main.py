from fastapi import FastAPI
from app.api.routes import usuarios, pokemons

app = FastAPI(
    title="Pokemon API",
    description="API para gerenciamento de Pokemon",
    version="1.0.0"
)

# Registrar as rotas
app.include_router(usuarios.router)
app.include_router(pokemons.router)


@app.get("/")
async def root():
    return {"message": "API Pokemon está funcionando!"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

