from fastapi import FastAPI
from database import Base, engine
from models import user_profile
from routers.profile_router import router

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Smartfolio Backend Running"}

app.include_router(router)