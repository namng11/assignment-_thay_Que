from django.contrib.auth.models import AbstractUser
from django.db import models

class Customer(AbstractUser):
    address = models.TextField(blank=True, null=True)
    
    # Bạn không cần định nghĩa lại groups và user_permissions ở đây
    # Django sẽ tự động xử lý khi bạn khai báo AUTH_USER_MODEL trong settings