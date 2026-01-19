from django.contrib.auth.models import AbstractUser
from django.db import models

class Customer(AbstractUser):
    # Thêm các trường bổ sung ngoài username/password mặc định
    name = models.CharField(max_length=255, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.username