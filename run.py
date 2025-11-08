from flask import Flask, jsonify

# Импортируем напрямую из папки Routes
from app.Routes.ProductsRoute import products_bp
from app.Routes.SupplyRoute import supplies_bp


application = Flask(__name__)

application.register_blueprint(products_bp)
application.register_blueprint(supplies_bp)

@application.route('/')
def index():
    return jsonify({
        "message": "Система управления складом",
        "endpoints": {
            "products": {
                "GET /products": "Получить все товары",
                "POST /products": "Добавить новый товар",
                "GET /products/low-stock": "Товары с низким запасом",
                "POST /products/{id}/supply": "Добавить поставку для товара",
                "POST /products/{id}/sell": "Продать товар",
                "GET /products/{id}/supplies": "История поставок товара",
                "GET /products/{id}": "Получить товар по ID"
            },
            "supplies": {
                "GET /supplies": "Получить все поставки",
                "GET /supplies/{id}": "Получить поставку по ID"
            }
        }
    })

if __name__ == "__main__":
    application.run(debug=True, port=5111)