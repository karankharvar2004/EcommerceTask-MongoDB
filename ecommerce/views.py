from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from bson import ObjectId
from bson.errors import InvalidId

from .models import Product, Cart, CartItem, Order
from .serializers import ProductSerializer, CartSerializer, OrderSerializer


# ------------------ UTILITY ------------------

def get_object_safe(model, pk):
    try:
        return model.objects(id=ObjectId(pk)).first()
    except (InvalidId, TypeError):
        return None


# ------------------ PRODUCT ------------------

class ProductList(APIView):

    def get(self, request):
        products = Product.objects.order_by('-created_at')
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            product = serializer.save()
            return Response(
                ProductSerializer(product).data,
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetail(APIView):

    def get(self, request, pk):
        product = get_object_safe(Product, pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(ProductSerializer(product).data)

    def put(self, request, pk):
        product = get_object_safe(Product, pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            # safer update
            for key, value in serializer.validated_data.items():
                setattr(product, key, value)
            product.save()

            return Response(
                {"message": "Product updated successfully"},
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        product = get_object_safe(Product, pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(data=request.data, partial=True)

        if serializer.is_valid():
            for key, value in serializer.validated_data.items():
                setattr(product, key, value)
            product.save()

            return Response(
                {
                    "message": "Product partially updated",
                    "updated_fields": serializer.validated_data
                },
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        product = get_object_safe(Product, pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        product.delete()

        return Response(
            {"message": "Product deleted"},
            status=status.HTTP_204_NO_CONTENT
        )


# ------------------ CART ------------------

class AddToCart(APIView):

    def post(self, request):
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)
        cart_id = request.data.get('cart_id')

        # Validate quantity
        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError
        except:
            return Response(
                {"error": "Quantity must be a positive integer"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not product_id:
            return Response(
                {"error": "product_id required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        product = get_object_safe(Product, product_id)

        if not product:
            return Response(
                {"error": "Invalid product_id"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Get or create cart
        cart = get_object_safe(Cart, cart_id) if cart_id else None
        if not cart:
            cart = Cart().save()

        cart_item = CartItem.objects(cart=cart, product=product).first()

        if cart_item:
            cart_item.quantity += quantity
        else:
            cart_item = CartItem(
                cart=cart,
                product=product,
                quantity=quantity
            )

        cart_item.save()

        return Response({
            "message": "Added to cart",
            "cart_id": str(cart.id),
            "product": product.name,
            "quantity": cart_item.quantity
        }, status=status.HTTP_200_OK)


class RemoveFromCart(APIView):

    def post(self, request):
        cart_id = request.data.get('cart_id')
        product_id = request.data.get('product_id')

        if not cart_id or not product_id:
            return Response(
                {"error": "cart_id and product_id required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        cart = get_object_safe(Cart, cart_id)
        product = get_object_safe(Product, product_id)

        if not cart or not product:
            return Response(
                {"error": "Invalid cart_id or product_id"},
                status=status.HTTP_404_NOT_FOUND
            )

        cart_item = CartItem.objects(cart=cart, product=product).first()

        if not cart_item:
            return Response(
                {"error": "Item not found in cart"},
                status=status.HTTP_404_NOT_FOUND
            )

        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
            return Response(
                {"message": "Quantity decreased"},
                status=status.HTTP_200_OK
            )

        cart_item.delete()
        return Response(
            {"message": "Item removed from cart"},
            status=status.HTTP_200_OK
        )


class CartDetail(APIView):

    def get(self, request, pk):
        cart = get_object_safe(Cart, pk)

        if not cart:
            return Response(
                {"error": "Cart not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ------------------ CHECKOUT ------------------

class Checkout(APIView):

    def post(self, request):
        cart_id = request.data.get('cart_id')

        if not cart_id:
            return Response(
                {"error": "cart_id required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        cart = get_object_safe(Cart, cart_id)

        if not cart:
            return Response(
                {"error": "Cart not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        items = CartItem.objects(cart=cart)

        if not items:
            return Response(
                {"error": "Cart is empty"},
                status=status.HTTP_400_BAD_REQUEST
            )

        total = sum(item.product.price * item.quantity for item in items)

        order = Order(
            cart=cart,
            total_amount=total,
            is_paid=True
        )
        order.save()

        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED
        )