from app import app, db
from models import Product

with app.app_context():
    db.drop_all()
    db.create_all()

    products = [
        Product(
            name="iPhone 14",
            price=99900,
            description="Latest Apple iPhone with A15 Bionic chip",
            image_url="static/iphone.PNG"
        ),
        Product(
            name="Samsung Galaxy S23",
            price=89900,
            description="Samsung flagship phone with dynamic AMOLED",
            image_url="static/samsung.PNG"
        ),
        Product(
            name="OnePlus 11",
            price=74900,
            description="Flagship killer with Hasselblad camera tuning",
            image_url="static/one.PNG"
        ),
    ]

    db.session.bulk_save_objects(products)
    db.session.commit()
    print("✅ Database seeded with products")

