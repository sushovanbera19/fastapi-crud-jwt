from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from Authentication.auth import hash_password
from Models.user import User
from Schemas.user import UserCreate, UserUpdate
from Schemas.user import UserLogin
from Authentication.auth import verify_password, create_access_token

# CREATE USER
def create_user(db: Session, user: UserCreate):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        name=user.name,
        email=user.email,
        age=user.age,
        password=hash_password(user.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Could not create user")

# GET ALL USERS
def get_users(db: Session):

    return db.query(User).all()


# GET USER BY ID
def get_user(db: Session, user_id: int):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# UPDATE USER
def update_user(db: Session, user_id: int, user_data: UserUpdate):

    user = get_user(db, user_id)

    update_data = user_data.model_dump(exclude_unset=True)

    if "email" in update_data and update_data["email"] != user.email:

        existing_user = db.query(User).filter(
            User.email == update_data["email"]
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

    for key, value in update_data.items():
        setattr(user, key, value)

    try:
        db.commit()
        db.refresh(user)

        return user

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Could not update user"
        )


# DELETE USER
def delete_user(db: Session, user_id: int):

    user = get_user(db, user_id)

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}

# LOGIN USER
def login_user(db: Session, user: UserLogin):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user or not verify_password(
        user.password, db_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = create_access_token({"sub": db_user.email})

    return {
        "access_token": token,
        "token_type": "bearer"
    }