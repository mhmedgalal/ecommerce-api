from django.db import models
from django.contrib.auth.models import User


class Category(models.TextChoices):
    KIDS = 'Kids', 'Kids'
    HOME = 'Home', 'Home'
    MEN = 'Men', 'Men'
    GIRLS = 'Girls', 'Girls'


class Product(models.Model):
    name = models.CharField(max_length=50, default="", blank=False)
    description = models.TextField(max_length=1000, default="", blank=False)
    price = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    brand = models.CharField(max_length=50, default="", blank=False)
    category = models.CharField(max_length=50, choices=Category.choices)
    ratings = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Review(models.Model):
    product = models.ForeignKey(Product, null=True, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    comment = models.TextField(max_length=1000, default="", blank=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review of {self.product.name} by {self.user.username if self.user else 'Unknown'}"
