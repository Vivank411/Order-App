from fastapi import APIRouter

from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import SessionLocal

from app.models import CartItem

from app.dependencies import get_current_user

from fastapi import HTTPException

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.post("/add")

def add_to_cart(
    data: dict,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    existing_item = db.query(CartItem).filter(
        CartItem.user_id == current_user.id,
        CartItem.product_id == data["product_id"]
    ).first()

    if existing_item:
        existing_item.quantity += data["quantity"]
    else:
        cart = CartItem(
            user_id=current_user.id,
            product_id=data["product_id"],
            quantity=data["quantity"]
        )
        db.add(cart)

    db.commit()

    return {
        "message": "Added To Cart"
    }


@router.get("")

def get_cart(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    items = db.query(CartItem).filter(CartItem.user_id == current_user.id).all()
    return [
        {
            "id": item.id,
            "user_id": item.user_id,
            "product_id": item.product_id,
            "quantity": item.quantity
        }
        for item in items
    ]

@router.put("/update/{item_id}")
def update_cart_item(
    item_id: int,
    data: dict,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == current_user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    item.quantity = data["quantity"]
    db.commit()
    return {"message": "Cart updated"}

@router.delete("/remove/{item_id}")
def remove_cart_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == current_user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    db.delete(item)
    db.commit()
    return {"message": "Item removed"}