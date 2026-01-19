class AddToCartUseCase:
    def __init__(self, cart_repo):
        self.cart_repo = cart_repo

    def execute(self, customer_id, book_id):
        # Logic: Lấy giỏ hàng của khách, nếu chưa có thì tạo mới, sau đó thêm sách
        cart = self.cart_repo.get_or_create_cart(customer_id)
        return self.cart_repo.add_item_to_cart(cart.id, book_id)

class ViewCartUseCase:
    def __init__(self, cart_repo):
        self.cart_repo = cart_repo

    def execute(self, customer_id):
        return self.cart_repo.get_cart_by_customer(customer_id)