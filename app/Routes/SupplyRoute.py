from flask import Blueprint, jsonify
from app.Controllers.SupplyController import SupplyController

supplies_bp = Blueprint('supplies', __name__, url_prefix='/supplies')

@supplies_bp.route('/', methods=['GET'])
def supplies():
    """7. GET /supplies - Получить все поставки"""
    supplies = SupplyController.get()
    json_supplies = []
    for supply in supplies:
        json_supplies.append({
            "id": supply.id,
            "productId": supply.productId,
            "supplierName": supply.supplierName,
            "quantity": supply.quantity,
            "supplyDate": supply.supplyDate.isoformat() if supply.supplyDate else None,
            "created_at": supply.created_at.isoformat() if supply.created_at else None
        })
    return jsonify(json_supplies), 200

@supplies_bp.route('/<int:id>')
def supply(id):
    """Получить поставку по ID"""
    supply = SupplyController.show(id)
    if supply:
        return jsonify({
            "id": supply.id,
            "productId": supply.productId,
            "supplierName": supply.supplierName,
            "quantity": supply.quantity,
            "supplyDate": supply.supplyDate.isoformat() if supply.supplyDate else None,
            "created_at": supply.created_at.isoformat() if supply.created_at else None
        }), 200
    else:
        return jsonify({
            'success': False,
            "message": "Поставка не найдена"
        }), 404