from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.user import controller
from app.modules.user.schemas import UserCreate, UserUpdate
from app.modules.user.middleware import require_api_key

# Public — no auth
public_router = APIRouter(prefix="/user", tags=["User"])

# Protected — X-API-KEY required
protected_router = APIRouter(
    prefix="/user",
    tags=["User"],
    dependencies=[Depends(require_api_key)],
)


@public_router.post("/create", status_code=201)
def create_user_public(data: UserCreate, db: Session = Depends(get_db)):
    return controller.create_user(data, db)


@protected_router.post("/", status_code=201)
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    return controller.create_user(data, db)


@protected_router.get("/all")
def get_all_users(db: Session = Depends(get_db)):
    return controller.get_all_users(db)


@protected_router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return controller.get_user_by_id(user_id, db)


@protected_router.put("/{user_id}")
def update_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    return controller.update_user(user_id, data, db)


@protected_router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return controller.delete_user(user_id, db)
