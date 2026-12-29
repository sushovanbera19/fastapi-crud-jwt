from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from Database.database import get_db
from Schemas.user import UserCreate, UserUpdate, UserResponse,UserLogin
from Services import user_service


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# CREATE USER
@router.post("/", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate, db: Session = Depends(get_db)):

    return user_service.create_user(db, user)


# GET ALL USERS
@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):

    return user_service.get_users(db)


# GET USER BY ID
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):

    return user_service.get_user(db, user_id)


# UPDATE USER
@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user: UserUpdate,
    db: Session = Depends(get_db)
):

    return user_service.update_user(db, user_id, user)


# DELETE USER
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    return user_service.delete_user(db, user_id)


# LOGIN
@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    return user_service.login_user(db, user)