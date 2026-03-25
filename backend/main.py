from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from models import user_profile, certification
from database import Base, engine
from routers.profile_router import router as profile_router
from routers.certification_router import router as certification_router

app = FastAPI()

#Create database tables

Base.metadata.create_all(bind=engine)

#Serve uploaded files (photos + certificates)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
def root():
 return {"message": "Smartfolio Backend Running"}

#Include routers

app.include_router(profile_router)
app.include_router(certification_router)