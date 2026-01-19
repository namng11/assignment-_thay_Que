from django.shortcuts import render, redirect
from .forms import CustomerCreationForm

def signup(request):
    if request.method == 'POST':
        form = CustomerCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login') # Chuyển hướng sang trang đăng nhập sau khi đăng ký xong
    else:
        form = CustomerCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})