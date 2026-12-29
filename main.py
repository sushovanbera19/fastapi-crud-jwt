from fastapi import FastAPI

from Database.database import Base, engine
from Models.user import User
from Routes.user_routes import router as user_router


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="User CRUD API",
    description="FastAPI + MySQL CRUD Operations",
    version="1.0.0"
)


# Register user routes
app.include_router(user_router)


@app.get("/")
def home():
    return {"message": "FastAPI CRUD API is running"}