from flask import Blueprint, request, jsonify
from flask_login import login_required
from models import db, Equipment
from extensions import socketio

equipment_bp = Blueprint("equipment", __name__, url_prefix="/api/equipment")
VALID_STATUSES = {"Available", "In Use", "Maintenance"}

@equipment_bp.get("")
@login_required
def list_equipment():
    return jsonify([item.to_dict() for item in Equipment.query.order_by(Equipment.id.desc()).all()])

@equipment_bp.post("")
@login_required
def create_equipment():
    data = request.get_json(silent=True) or {}
    name, item_type, status = (data.get("name") or "").strip(), (data.get("type") or "").strip(), data.get("status", "Available")
    if not name or not item_type:
        return jsonify({"error": "Name and type are required."}), 400
    if status not in VALID_STATUSES:
        return jsonify({"error": "Invalid status."}), 400
    item = Equipment(name=name, type=item_type, status=status)
    db.session.add(item)
    db.session.commit()
    socketio.emit("equipment_changed", {"action": "created", "item": item.to_dict()})
    return jsonify(item.to_dict()), 201

@equipment_bp.route("/<int:item_id>", methods=["PUT", "DELETE"])
@login_required
def modify_equipment(item_id):
    item = db.session.get(Equipment, item_id)
    if not item:
        return jsonify({"error": "Equipment not found."}), 404
    if request.method == "DELETE":
        removed = item.to_dict()
        db.session.delete(item)
        db.session.commit()
        socketio.emit("equipment_changed", {"action": "deleted", "item": removed})
        return jsonify({"message": "Equipment deleted."})
    data = request.get_json(silent=True) or {}
    name = data.get("name", item.name)
    item_type = data.get("type", item.type)
    status = data.get("status", item.status)
    if not isinstance(name, str) or not name.strip() or not isinstance(item_type, str) or not item_type.strip():
        return jsonify({"error": "Name and type are required."}), 400
    if status not in VALID_STATUSES:
        return jsonify({"error": "Invalid status."}), 400
    item.name, item.type, item.status = name.strip(), item_type.strip(), status
    db.session.commit()
    socketio.emit("equipment_changed", {"action": "updated", "item": item.to_dict()})
    return jsonify(item.to_dict())
