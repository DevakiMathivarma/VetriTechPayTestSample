from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Product(db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(200), nullable=False)
    price    = db.Column(db.Integer, nullable=False)  # in cents
    description = db.Column(db.Text, nullable=True) 
    image_url = db.Column(db.String(255))

class Order(db.Model):
    id         = db.Column(db.Integer, primary_key=True)
    stripe_id  = db.Column(db.String(200), nullable=False)
    amount     = db.Column(db.Integer, nullable=False)
    status     = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
