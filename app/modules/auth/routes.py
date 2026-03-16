from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.auth import controller
from app.modules.auth.schemas import RegisterInput, LoginInput, UpdatePasswordInput

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", status_code=201)
def register(data: RegisterInput, db: Session = Depends(get_db)):
    return controller.register(data, db)


@router.post("/login")
def login(data: LoginInput, db: Session = Depends(get_db)):
    return controller.login(data, db)


@router.post("/update-password")
def update_password(data: UpdatePasswordInput, db: Session = Depends(get_db)):
    return controller.update_password(data, db)
