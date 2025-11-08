from flask import Blueprint, jsonify, request
from app.Controllers.ProductController import ProductController

products_bp = Blueprint('products', __name__, url_prefix='/products')


@products_bp.route('/',methods=['GET'])
def products():
    """1. GET /products - Получить все товары"""
    products = ProductController.get()
    json_products = []
    for product in products:
        json_products.append({
            "id": product.id,
            "name": product.name,
            "sku": product.sku,
            "currentStock": product.currentStock,
            "minStock": product.minStock,
            "created_at": product.created_at.isoformat() if product.created_at else None
        })
    return jsonify(json_products), 200


@products_bp.route('/', methods=["POST"])
def add():
    """2. POST /products - Добавить новый товар"""
    data = request.get_json()
    if not data or 'name' not in data or 'sku' not in data:
        return jsonify({
            "success": False,
            "message": "Заполните поля name и sku для создания товара"
        }), 400
    else:
        try:
            ProductController.add(
                name=data['name'],
                sku=data['sku'],
                currentStock=data.get('currentStock', 0),
                minStock=data.get('minStock', 0)
            )
            return jsonify({
                "success": True,
                "message": "Товар создан"
            }), 200
        except Exception as e:
            return jsonify({
                "success": False,
                "message": str(e)
            }), 400


@products_bp.route('/low-stock')
def low_stock():
    """3. GET /products/low-stock - Товары с низким запасом"""
    products = ProductController.get_low_stock()
    json_products = []
    for product in products:
        json_products.append({
            "id": product.id,
            "name": product.name,
            "sku": product.sku,
            "currentStock": product.currentStock,
            "minStock": product.minStock,
            "deficit": product.minStock - product.currentStock
        })
    return jsonify(json_products), 200


@products_bp.route('/<int:id>/supply', methods=["POST"])
def add_supply(id):
    """4. POST /products/{id}/supply - Добавить поставку для товара"""
    product = ProductController.show(id)
    if not product:
        return jsonify({
            "success": False,
            "message": "Товар не найден"
        }), 404

    data = request.get_json()
    if not data or 'supplierName' not in data or 'quantity' not in data:
        return jsonify({
            "success": False,
            "message": "Заполните поля supplierName и quantity"
        }), 400

    ProductController.add_supply(
        product_id=id,
        supplierName=data['supplierName'],
        quantity=data['quantity']
    )
    return jsonify({
        "success": True,
        "message": f"Поставка добавлена, остаток обновлен"
    }), 200


@products_bp.route('/<int:id>/sell', methods=["POST"])
def sell_product(id):
    """5. POST /products/{id}/sell - Продать товар"""
    product = ProductController.show(id)
    if not product:
        return jsonify({
            "success": False,
            "message": "Товар не найден"
        }), 404

    data = request.get_json()
    if not data or 'quantity' not in data:
        return jsonify({
            "success": False,
            "message": "Заполните поле quantity"
        }), 400

    if ProductController.sell_product(id, data['quantity']):
        return jsonify({
            "success": True,
            "message": f"Товар продан, остаток обновлен"
        }), 200
    else:
        return jsonify({
            "success": False,
            "message": "Недостаточно товара на складе",
            "currentStock": product.currentStock
        }), 400


@products_bp.route('/<int:id>/supplies')
def product_supplies(id):
    """6. GET /products/{id}/supplies - История поставок товара"""
    product = ProductController.show(id)
    if not product:
        return jsonify({
            "success": False,
            "message": "Товар не найден"
        }), 404

    supplies = ProductController.get_product_supplies(id)
    json_supplies = []
    for supply in supplies:
        json_supplies.append({
            "id": supply.id,
            "supplierName": supply.supplierName,
            "quantity": supply.quantity,
            "supplyDate": supply.supplyDate.isoformat() if supply.supplyDate else None,
            "created_at": supply.created_at.isoformat() if supply.created_at else None
        })
    return jsonify(json_supplies), 200


@products_bp.route('/<int:id>')
def product(id):
    """Получить товар по ID"""
    product = ProductController.show(id)
    if product:
        return jsonify({
            "id": product.id,
            "name": product.name,
            "sku": product.sku,
            "currentStock": product.currentStock,
            "minStock": product.minStock,
            "created_at": product.created_at.isoformat() if product.created_at else None
        }), 200
    else:
        return jsonify({
            'success': False,
            "message": "Товар не найден"
        }), 404