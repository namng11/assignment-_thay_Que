from django.urls import path
from . import views
urlpatterns = [
    path('api/user/<int:user_id>/', views.api_user_detail),
]