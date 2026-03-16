import os
from fastapi import FastAPI
from dotenv import load_dotenv
from app.database import Base, engine
from app.modules.auth.routes import router as auth_router
from app.modules.user.routes import public_router, protected_router

load_dotenv()

# Run AutoMigrate — creates tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User CRUD API",
    description="RESTful user management API — FastAPI, SQLAlchemy, PostgreSQL",
    version="1.0.0",
)

# Public routes
app.include_router(auth_router)
app.include_router(public_router)

# Protected routes (X-API-KEY required)
app.include_router(protected_router)


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
