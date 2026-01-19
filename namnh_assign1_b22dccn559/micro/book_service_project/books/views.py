from django.http import JsonResponse
from .models import Book

def api_book_list(request):
    books = list(Book.objects.values())
    return JsonResponse(books, safe=False)