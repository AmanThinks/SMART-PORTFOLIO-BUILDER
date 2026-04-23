from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from models import user_profile, certification
from database import Base, engine
from routers.profile_router import router as profile_router
from routers.certification_router import router as certification_router
from config import BASE_DIR, GENERATED_PORTFOLIOS_DIR, UPLOADS_DIR, ensure_runtime_dirs

app = FastAPI()
ensure_runtime_dirs()

# Allow React frontend to call FastAPI APIs
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Serve uploaded files
app.mount("/uploads", StaticFiles(directory=UPLOADS_DIR), name="uploads")
app.mount(
    "/generated_portfolios",
    StaticFiles(directory=GENERATED_PORTFOLIOS_DIR),
    name="generated_portfolios",
)

@app.get("/")
def root():
    return {"message": "Smartfolio Backend Running"}

# Include routers
app.include_router(profile_router)
app.include_router(certification_router)
