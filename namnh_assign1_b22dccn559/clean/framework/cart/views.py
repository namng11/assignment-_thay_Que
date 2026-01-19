from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from infrastructure.repositories import MySQLCartRepository
from usecases.cart_usecases import AddToCartUseCase, ViewCartUseCase

@login_required
def add_to_cart(request, book_id):
    repo = MySQLCartRepository()
    use_case = AddToCartUseCase(repo)
    use_case.execute(request.user.id, book_id)
    return redirect('view_cart')

@login_required
def view_cart(request):
    repo = MySQLCartRepository()
    use_case = ViewCartUseCase(repo)
    cart = use_case.execute(request.user.id)
    return render(request, 'cart/view_cart.html', {'items': cart.items})