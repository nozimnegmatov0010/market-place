from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    CartViewSet,
    CategoryViewSet,
    OrderViewSet,
    ProductViewSet,
    ReviewViewSet,
    ShopViewSet,
)

router = DefaultRouter()
router.register("shops", ShopViewSet, basename="shop")
router.register("categories", CategoryViewSet, basename="category")
router.register("products", ProductViewSet, basename="product")
router.register("cart", CartViewSet, basename="cart")
router.register("orders", OrderViewSet, basename="order")
router.register("reviews", ReviewViewSet, basename="review")

urlpatterns = [
    path("", include(router.urls)),
]