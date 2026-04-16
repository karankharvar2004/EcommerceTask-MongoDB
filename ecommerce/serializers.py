from rest_framework import serializers
from .models import Product, CartItem, Cart, Order


class ProductSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    name = serializers.CharField()
    description = serializers.CharField(required=False)
    price = serializers.FloatField()
    stock = serializers.IntegerField()

    def create(self, validated_data):
        return Product.objects.create(**validated_data)


class CartItemSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    product = serializers.CharField()
    product_name = serializers.SerializerMethodField()
    price = serializers.SerializerMethodField()
    quantity = serializers.IntegerField()
    subtotal = serializers.SerializerMethodField()

    def get_product_name(self, obj):
        return obj.product.name

    def get_price(self, obj):
        return obj.product.price

    def get_subtotal(self, obj):
        return obj.product.price * obj.quantity


class CartSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    items = serializers.SerializerMethodField()
    total = serializers.SerializerMethodField()
    created_at = serializers.DateTimeField()

    def get_items(self, obj):
        items = CartItem.objects(cart=obj)
        return CartItemSerializer(items, many=True).data

    def get_total(self, obj):
        items = CartItem.objects(cart=obj)
        return sum(item.product.price * item.quantity for item in items)


class OrderSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    cart = serializers.SerializerMethodField()
    total_amount = serializers.FloatField()
    is_paid = serializers.BooleanField()
    created_at = serializers.DateTimeField()

    def get_cart(self, obj):
        return CartSerializer(obj.cart).data