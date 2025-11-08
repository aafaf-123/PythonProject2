from app.Models.Supply import Supply

class SupplyController:
    """
    Контроллер для управления поставками
    """

    @classmethod
    def get(cls):
        """GET /supplies - Получить все поставки"""
        return Supply.select()

    @classmethod
    def show(cls, id):
        """Получить поставку по ID"""
        return Supply.get_or_none(Supply.id == id)

    @classmethod
    def add(cls, product_id, supplierName, quantity):
        """Добавить поставку"""
        Supply.create(
            productId=product_id,
            supplierName=supplierName,
            quantity=quantity
        )


if __name__ == "__main__":
    pass