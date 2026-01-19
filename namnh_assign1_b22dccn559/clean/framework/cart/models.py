from django.db import models
from django.conf import settings
from books.models import Book

class Cart(models.Model):
    customer = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    # Sửa từ 'on_row_delete' thành 'on_delete'
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE) 
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)