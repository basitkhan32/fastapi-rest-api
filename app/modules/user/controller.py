from datetime import datetime, timezone
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.modules.user.model import User
from app.modules.user.schemas import UserCreate, UserUpdate


def create_user(data: UserCreate, db: Session):
    user = User(**data.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "User created successfully", "user": user}


def get_all_users(db: Session):
    users = db.query(User).filter(User.deleted_at == None).all()
    return {"message": "Users fetched successfully", "users": users}


def get_user_by_id(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id, User.deleted_at == None).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")
    return {"message": f"User with id {user_id} fetched successfully", "user": user}


def update_user(user_id: int, data: UserUpdate, db: Session):
    user = db.query(User).filter(User.id == user_id, User.deleted_at == None).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)
    return {"message": "User updated successfully", "user": user}


def delete_user(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id, User.deleted_at == None).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")

    # Soft delete — mirrors GORM's DeletedAt behaviour
    user.deleted_at = datetime.now(timezone.utc)
    db.commit()
    return {"message": f"User deleted successfully with id: {user_id}"}
