# D:\nhnam_clean\infrastructure\repositories.py

# Import từ các Django apps bên trong framework
from books.models import Book as DjangoBook
from cart.models import Cart as DjangoCart, CartItem as DjangoCartItem

# Import từ domain layer ở ngoài
from domain.models import Book as DomainBook, Cart as DomainCart, CartItem as DomainCartItem

class MySQLBookRepository:
    def get_all(self):
        django_books = DjangoBook.objects.all()
        return [DomainBook(b.id, b.title, b.author, b.price, b.stock) for b in django_books]

    def get_by_id(self, book_id):
        b = DjangoBook.objects.get(id=book_id)
        return DomainBook(b.id, b.title, b.author, b.price, b.stock)

# ĐẢM BẢO CLASS NÀY TÊN CHÍNH XÁC LÀ MySQLCartRepository
class MySQLCartRepository:
    def get_or_create_cart(self, customer_id):
        django_cart, created = DjangoCart.objects.get_or_create(customer_id=customer_id)
        return DomainCart(django_cart.id, django_cart.customer_id)

    def add_item_to_cart(self, cart_id, book_id):
        item, created = DjangoCartItem.objects.get_or_create(cart_id=cart_id, book_id=book_id)
        if not created:
            item.quantity += 1
            item.save()
        return True

    def get_cart_by_customer(self, customer_id):
        try:
            django_cart = DjangoCart.objects.get(customer_id=customer_id)
            django_items = django_cart.items.all()
            domain_items = [
                DomainCartItem(
                    item.id, 
                    DomainBook(item.book.id, item.book.title, item.book.author, item.book.price, item.book.stock),
                    item.quantity
                ) for item in django_items
            ]
            return DomainCart(django_cart.id, django_cart.customer_id, domain_items)
        except DjangoCart.DoesNotExist:
            return DomainCart(None, customer_id, [])