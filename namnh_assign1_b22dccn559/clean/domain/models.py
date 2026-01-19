class Book:
    def __init__(self, id, title, author, price, stock):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.stock = stock

class Customer:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

class CartItem:
    def __init__(self, id, book, quantity):
        self.id = id
        self.book = book  # Đây là đối tượng Book từ Domain
        self.quantity = quantity

class Cart:
    def __init__(self, id, customer_id, items=None):
        self.id = id
        self.customer_id = customer_id
        self.items = items or [] # Danh sách các đối tượng CartItem