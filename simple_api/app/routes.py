from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app import controllers, schemas, models
from app.schemas import UserUpdate
from app.controllers import update_user
from app.schemas import UserPut
from app.controllers import put_user


router = APIRouter(tags=["Users"])


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/users", response_model=List[schemas.UserResponse])
def list_users(
    role: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    return controllers.get_users(db, role)


@router.get("/users/{user_id}", response_model=schemas.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = controllers.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post(
    "/users",
    response_model=schemas.UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    return controllers.create_user(db, user)


@router.delete("/users/{user_id}", response_model=schemas.UserResponse)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = controllers.delete_user(db, user_id)
    return user

@router.patch("/users/{user_id}")
def patch_user(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    return update_user(user_id, user_data, db)

@router.put("/users/{user_id}")
def replace_user(
    user_id: int,
    user_data: UserPut,
    db: Session = Depends(get_db)
):
    return put_user(user_id, user_data, db)