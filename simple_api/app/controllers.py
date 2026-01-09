from sqlalchemy.orm import Session
from app import models, schemas
from app.models import User
from app.schemas import UserUpdate
from fastapi import HTTPException, status
from app.schemas import UserPut

def get_users(db: Session, role: str | None = None):
    query = db.query(models.User)
    if role:
        query = query.filter(models.User.role == role)
    return query.all()


def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def create_user(db: Session, user: schemas.UserCreate):
    new_user = models.User(
        name=user.name,
        email=user.email,
        role=user.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def delete_user(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
    if not user:
        raise HTTPException(404, "User not found")
    return user

def update_user(user_id: int, user_data: UserUpdate, db: Session):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Update only provided fields
    if user_data.name is not None:
        user.name = user_data.name

    if user_data.email is not None:
        user.email = user_data.email

    db.commit()
    db.refresh(user)

    return user

def put_user(user_id: int, user_data: UserPut, db: Session):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Full replacement
    user.name = user_data.name
    user.email = user_data.email

    db.commit()
    db.refresh(user)

    return user