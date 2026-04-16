from mongoengine import (
    Document, StringField, FloatField, IntField,
    DateTimeField, BooleanField, ReferenceField
)
from datetime import datetime


class Product(Document):
    name = StringField(required=True)
    description = StringField()
    price = FloatField(required=True)
    stock = IntField(default=0)
    created_at = DateTimeField(default=datetime.utcnow)


class Cart(Document):
    created_at = DateTimeField(default=datetime.utcnow)


class CartItem(Document):
    cart = ReferenceField(Cart, required=True)
    product = ReferenceField(Product, required=True)
    quantity = IntField(default=1)


class Order(Document):
    cart = ReferenceField(Cart)
    total_amount = FloatField()
    is_paid = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.utcnow)