from fastapi import APIRouter

from sqlalchemy.orm import Session

from fastapi import Depends

from app.database import SessionLocal

from app.models import Product

from app.dependencies import get_current_user

router = APIRouter(
    tags=["Products"]
)

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get("/products")

def get_products(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):

    products = db.query(Product).all()

    return [
        {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "category": p.category,
            "image": p.image,
            "mrp": p.mrp,
            "price": p.price
        }
        for p in products
    ]