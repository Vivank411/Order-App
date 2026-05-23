from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User
from app.schemas import UserCreate, UserLogin
from app.auth import create_access_token
import hashlib

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed_password = hashlib.sha256(user.password.encode()).hexdigest()
    new_user = User(email=user.email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered"}


# ✅ This is for your app / Postman — accepts JSON
@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid email")

    hashed_password = hashlib.sha256(user.password.encode()).hexdigest()
    if hashed_password != db_user.password:
        raise HTTPException(status_code=400, detail="Invalid password")

    token = create_access_token({"sub": db_user.email, "id": db_user.id})
    return {"access_token": token}


# ✅ This is ONLY for Swagger UI Authorize button — accepts form data
@router.post("/swagger-login")
def swagger_login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    # form_data.username holds the email in Swagger form
    db_user = db.query(User).filter(User.email == form_data.username).first()
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid email")

    hashed_password = hashlib.sha256(form_data.password.encode()).hexdigest()
    if hashed_password != db_user.password:
        raise HTTPException(status_code=400, detail="Invalid password")

    token = create_access_token({"sub": db_user.email, "id": db_user.id})
    return {
        "access_token": token,
        "token_type": "bearer"  # ← Swagger requires this field
    }