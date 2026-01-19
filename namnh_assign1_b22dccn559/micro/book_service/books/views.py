from django.http import JsonResponse
from .models import Book

def api_book_list(request):
    books = list(Book.objects.values('id', 'title', 'author', 'price', 'stock'))
    return JsonResponse(books, safe=False)

def api_book_detail(request, book_id):
    try:
        book = Book.objects.values().get(id=book_id)
        return JsonResponse(book)
    except Book.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)