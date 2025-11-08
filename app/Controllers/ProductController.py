from app.Models.Product import Product
from app.Models.Supply import Supply
from peewee import IntegrityError
class ProductController:
    """
    Контроллер для управления товарами
    """

    @classmethod
    def add(cls, name, sku, currentStock=0, minStock=0):
        """POST /products - Добавить новый товар"""
        try:
            Product.create(
                name=name,
                sku=sku,
                currentStock=currentStock,
                minStock=minStock
            )
            return True
        except IntegrityError:
            raise Exception(f"Товар с SKU '{sku}' уже существует")

    @classmethod
    def get_low_stock(cls):
        """GET /products/low-stock - Товары с низким запасом"""
        return Product.select().where(Product.currentStock < Product.minStock)

    @classmethod
    def add_supply(cls, product_id, supplierName, quantity):
        """POST /products/{id}/supply - Добавить поставку для товара"""
        # Добавляем поставку
        Supply.create(
            productId=product_id,
            supplierName=supplierName,
            quantity=quantity
        )
        # Увеличиваем currentStock
        product = Product.get(Product.id == product_id)
        Product.update(currentStock=product.currentStock + quantity).where(Product.id == product_id).execute()

    @classmethod
    def sell_product(cls, product_id, quantity):
        """POST /products/{id}/sell - Продать товар"""
        product = Product.get(Product.id == product_id)
        if product.currentStock >= quantity:
            Product.update(currentStock=product.currentStock - quantity).where(Product.id == product_id).execute()
            return True
        else:
            return False  # Недостаточно товара

    @classmethod
    def get_product_supplies(cls, product_id):
        """GET /products/{id}/supplies - История поставок товара"""
        return Supply.select().where(Supply.productId == product_id)

    @classmethod
    def show(cls, id):
        """Получить товар по ID"""
        return Product.get_or_none(Product.id == id)

    @classmethod
    def show_sku(cls, sku):
        """Получить товар по SKU"""
        return Product.get_or_none(Product.sku == sku)


if __name__ == "__main__":
    pass
