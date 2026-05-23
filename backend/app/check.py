from app.database import SessionLocal

from app.models import Product

db = SessionLocal()

products = db.query(Product).all()

print(products)