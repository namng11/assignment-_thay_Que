from django.shortcuts import render
from infrastructure.repositories import MySQLBookRepository
from usecases.book_usecases import GetBookCatalogUseCase

def book_list(request):
    repository = MySQLBookRepository()
    use_case = GetBookCatalogUseCase(repository)
    books = use_case.execute() # Lấy dữ liệu dạng Domain Entities
    return render(request, 'books/book_list.html', {'books': books})