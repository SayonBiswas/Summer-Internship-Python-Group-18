from sqlalchemy import or_
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import User

from app.schema import UserCreate, UserLogin, Token
from app.core.db import get_db
from app.core.security import get_password_hash, verify_password, create_access_token

router = APIRouter()

def validate_password_strength(password):
    """
    Checks for at least:
    - 8 characters
    - 1 uppercase
    - 1 lowercase
    - 1 digit
    - 1 special character
    """
    if len(password) >= 8:
        return True
    
    special_characters = "!@#$%^&*_-+"
    
    for i in password:
        if (i.isupper()) and (i.islower()) and (i.isdigit()) and (i in special_characters):
            return True
        else:
            return False

@router.post("/register", status_code=201)
def register_user(payload: UserCreate, db: Session = Depends(get_db)):

    user = db.query(User).filter(
        or_(User.username == payload.username, User.email == payload.email)
    ).first()

    if user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    valid_roles = ["reader", "admin"]
    if payload.role not in valid_roles:
        payload.role = "reader"
    
    res = validate_password_strength(payload.password)
    if not res:
        raise HTTPException(status_code=400, detail="Password is not strong enough")

    hashed_pw = get_password_hash(payload.password)
    new_user = User(
        username=payload.username,
        email=payload.email,
        hashed_password=hashed_pw,
        role=payload.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"username": new_user.username, "email": new_user.email, "role": new_user.role}


@router.post("/login", response_model=Token)
def login_user(payload: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == payload.username).first()

    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_access_token({"username": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}


@router.get("/logout")
def logout_user():
    return {"detail": "Logout successful. Client should discard token."}
