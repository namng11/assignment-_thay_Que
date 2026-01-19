from django.urls import path
from . import views
urlpatterns = [
    path('api/books/', views.api_book_list),
    path('api/books/<int:book_id>/', views.api_book_detail),
]