from django.shortcuts import render, redirect
from .forms import CustomerCreationForm # Đảm bảo bạn đã copy file forms.py từ Ver A

def signup(request):
    if request.method == 'POST':
        form = CustomerCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomerCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})