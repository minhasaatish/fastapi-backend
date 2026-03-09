from fastapi import FastAPI
from .database import engine
from . import models

app = FastAPI()

# For now we create tables directly (temporary)
models.Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message": "Backend is alive"}