from django.db import models

class CartItem(models.Model):
    user_id = models.IntegerField()  # ID từ Customer Service
    book_id = models.IntegerField()  # ID từ Book Service
    quantity = models.PositiveIntegerField(default=1)