from django.core.cache import cache
from rest_framework import permissions, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from .models import Cart, Category, Order, Product, Review, Shop,OrderItem
from .permissions import IsOwner, IsOwnerOrReadOnly, IsShopOwnerOnProduct
from .serializers import (
    CartSerializer,
    CategorySerializer,
    OrderSerializer,
    ProductSerializer,
    ReviewSerializer,
    ShopSerializer,
)


class ShopViewSet(viewsets.ModelViewSet):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsShopOwnerOnProduct]
    filterset_fields = ["shop", "category", "is_active"]
    search_fields = ["title", "description"]
    ordering_fields = ["price", "cr_at"]

    def list(self, request, *args, **kwargs):
        cache_key = f"products:list:{request.META.get('QUERY_STRING', '')}"

        cached_data = cache.get(cache_key)
        if cached_data is not None:
            print('from redis')
            return Response(cached_data)

        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            print('From db')
            serializer = self.get_serializer(page, many=True)
            data = self.get_paginated_response(serializer.data).data
        else:
            serializer = self.get_serializer(queryset, many=True)
            data = serializer.data

        cache.set(cache_key, data, timeout=300)
        return Response(data)


class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related("items")

    def perform_create(self, serializer):
        cart_items = Cart.objects.select_related("product", "product__shop").filter(
            user=self.request.user
        )
        if not cart_items.exists():
            raise ValidationError("Корзина пуста.")

        total_price = 0
        order = serializer.save(user=self.request.user, total_price=0)

        for item in cart_items:
            total_price += item.product.price * item.quantity
            OrderItem.objects.create(
                order=order,
                product=item.product,
                shop=item.product.shop,
                quantity=item.quantity,
                price=item.product.price,
            )

        order.total_price = total_price
        order.save(update_fields=["total_price"])
        cart_items.delete()


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filterset_fields = ["product", "rating"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)