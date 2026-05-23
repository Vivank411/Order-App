from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models import Order
from app.dependencies import get_db, get_current_user

router = APIRouter(prefix="/orders")


@router.post("")
def place_order(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    order = Order(
        customer_id=user.id,
        status="Pending"
    )

    db.add(order)
    db.commit()

    return {"message": "Order Placed"}


@router.get("/my")
def my_orders(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Order).filter(
        Order.customer_id == user.id
    ).all()