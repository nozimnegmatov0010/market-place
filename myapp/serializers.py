from rest_framework import serializers
from .models import Cart, Category, Order, OrderItem, Product, Review, Shop


class ShopSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Shop
        fields = ("id", "user", "title", "description", "cr_at")
        read_only_fields = ("cr_at",)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "title")


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = (
            "id",
            "shop",
            "category",
            "title",
            "description",
            "price",
            "stock",
            "is_active",
            "cr_at",
        )
        read_only_fields = ("cr_at",)


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ("id", "user", "product", "quantity", "cr_at")
        read_only_fields = ("user", "cr_at")


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ("id", "product", "shop", "quantity", "price")


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ("id", "user", "total_price", "status", "items", "cr_at")
        read_only_fields = ("user","total_price", "cr_at")


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ("id", "user", "product", "rating", "comment", "cr_at")
        read_only_fields = ("user", "cr_at")