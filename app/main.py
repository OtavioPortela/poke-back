from fastapi import FastAPI

app = FastAPI(
    title="Pokemon API",
    description="API para gerenciamento de Pokemon",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {"message": "API Pokemon está funcionando!"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

