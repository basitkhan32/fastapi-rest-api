from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.modules.user.model import User
from app.modules.auth.schemas import RegisterInput, LoginInput, UpdatePasswordInput


def register(data: RegisterInput, db: Session):
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        name=data.name,
        email=data.email,
        age=data.age,
        password=data.password,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "User registered successfully", "user": user}


def login(data: LoginInput, db: Session):
    user = db.query(User).filter(
        User.email == data.email,
        User.password == data.password,
        User.deleted_at == None,
    ).first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid email or password")
    return {"message": "User logged in successfully", "user": user}


def update_password(data: UpdatePasswordInput, db: Session):
    user = db.query(User).filter(
        User.email == data.email,
        User.password == data.old_password,
        User.deleted_at == None,
    ).first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid email or password")

    user.password = data.new_password
    db.commit()
    db.refresh(user)
    return {"message": "Password updated successfully", "user": user}
