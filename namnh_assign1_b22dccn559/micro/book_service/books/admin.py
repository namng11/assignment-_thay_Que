from django.contrib import admin
from .models import Book

# Đăng ký model Book để nó xuất hiện trong trang Admin
admin.site.register(Book)