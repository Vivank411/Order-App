from app.database import SessionLocal

from app.models import Product

db = SessionLocal()

foods = [

    {
        "name": "Burger",
        "description": "Cheesy Burger",
        "category": "Fast Food",
        "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd",
        "mrp": 150,
        "price": 120
    },

    {
        "name": "Pizza",
        "description": "Italian Pizza",
        "category": "Italian",
        "image": "https://images.unsplash.com/photo-1513104890138-7c749659a591",
        "mrp": 350,
        "price": 299
    },

    {
        "name": "Pasta",
        "description": "Creamy Pasta",
        "category": "Italian",
        "image": "https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9",
        "mrp": 250,
        "price": 199
    },

    {
        "name": "Fries",
        "description": "Crispy Fries",
        "category": "Snacks",
        "image": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877",
        "mrp": 100,
        "price": 80
    }

]

for food in foods:

    exists = db.query(Product)\
        .filter(Product.name == food["name"])\
        .first()

    if not exists:

        db.add(Product(**food))

db.commit()

print("Products Seeded")