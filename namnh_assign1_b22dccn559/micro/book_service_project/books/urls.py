from django.urls import path
from . import views

urlpatterns = [
    path('api/books/', views.api_book_list, name='api_book_list'),
]