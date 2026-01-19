import requests
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import CartItem

def view_cart(request, user_id):
    # 1. Gọi sang Customer Service để lấy thông tin User
    user_resp = requests.get(f'http://127.0.0.1:8002/api/user/{user_id}/')
    if user_resp.status_code != 200:
        return JsonResponse({'error': 'User not found'}, status=404)
    user_data = user_resp.json()

    # 2. Lấy danh sách Item trong Database của Cart Service
    items = CartItem.objects.filter(user_id=user_id)
    cart_details = []

    for item in items:
        # 3. Với mỗi Item, gọi sang Book Service để lấy thông tin Sách
        book_resp = requests.get(f'http://127.0.0.1:8001/api/books/{item.book_id}/')
        if book_resp.status_code == 200:
            book_data = book_resp.json()
            cart_details.append({
                'title': book_data['title'],
                'price': book_data['price'],
                'quantity': item.quantity,
                'total': float(book_data['price']) * item.quantity
            })

    return render(request, 'cart/view.html', {
        'user': user_data,
        'cart_details': cart_details
    })

def add_to_cart(request, user_id, book_id):
    item, created = CartItem.objects.get_or_create(user_id=user_id, book_id=book_id)
    if not created:
        item.quantity += 1
        item.save()
    return redirect(f'/cart/view/{user_id}/')