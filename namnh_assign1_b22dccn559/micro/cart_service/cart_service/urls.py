from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Dòng này giúp kết nối các đường dẫn /cart/ vào hệ thống
    path('cart/', include('cart.urls')), 
]