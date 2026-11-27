from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from accounts.models import User


class Shop(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="shops",)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    cr_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Category(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title



class Product(models.Model):
    shop = models.ForeignKey(Shop,on_delete=models.CASCADE,related_name="products",)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True,blank=True,related_name="products",)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    cr_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Cart(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="cart_items",)
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="in_carts",)
    quantity = models.PositiveIntegerField(default=1)
    cr_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return f"{self.user} — {self.product} ({self.quantity})"


class Order(models.Model):
    STATUS = (
            ("pending", "В ожидании"),
            ("paid", "Оплачен"),
            ("delivered", "Доставлен"),
            ("cancelled", "Отменён"),
        )

    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="orders",)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=30,choices=STATUS,default='pending')
    cr_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.pk} ({self.user})"


class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name="items",)
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="order_items",)
    shop = models.ForeignKey(Shop,on_delete=models.CASCADE,related_name="order_items",)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product.title} x{self.quantity}"


class Review(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="reviews",)
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="reviews",)
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField(blank=True)
    cr_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.product.title} — {self.rating}/5"