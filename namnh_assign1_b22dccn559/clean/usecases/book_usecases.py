class GetBookCatalogUseCase:
    def __init__(self, book_repository):
        self.book_repository = book_repository

    def execute(self):
        # Gọi sang repository để lấy dữ liệu
        return self.book_repository.get_all()