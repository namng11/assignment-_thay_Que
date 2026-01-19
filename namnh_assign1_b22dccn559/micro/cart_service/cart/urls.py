from django.urls import path
from . import views
urlpatterns = [
    path('view/<int:user_id>/', views.view_cart),
    path('add/<int:user_id>/<int:book_id>/', views.add_to_cart),
]