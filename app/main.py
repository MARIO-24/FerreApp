from fastapi import FastAPI

app = FastAPI(
    title="FerreApp DamMA",
    version="1.0.0",
    description="API REST desacoplada para gestion de productos de ferreteria."
)

@app.get("/ping")
def ping():
    return {"message": "pong"}