
from fastapi import FastAPI
from database import engine, Base
from routes import farmers, fertilizers, crops, harvests

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(farmers.router)
app.include_router(crops.router)
app.include_router(fertilizers.router)
app.include_router(harvests.router)

@app.get("/")
def root():
    return {"message": "API is running"}