from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import Text

text_bp = Blueprint("text", __name__, url_prefix="/")


# ---------------- CREATE ----------------
@text_bp.route("/save", methods=["POST"])
def create_text():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    new_text = Text(text=data["text"])
    try:
        db.session.add(new_text)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

    return jsonify({"id": new_text.id, "text": new_text.text}), 201


# ---------------- READ ALL ----------------
@text_bp.route("/", methods=["GET"])
def get_texts():
    texts = Text.query.all()
    return jsonify([{"id": t.id, "text": t.text} for t in texts]), 200


# ---------------- READ ONE ----------------
@text_bp.route("/<int:text_id>", methods=["GET"])
def get_text(text_id):
    text = Text.query.get_or_404(text_id)
    return jsonify({"id": text.id, "text": text.text}), 200


# ---------------- UPDATE ----------------
@text_bp.route("/<int:text_id>", methods=["PUT", "PATCH"])
def update_text(text_id):
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    text = Text.query.get_or_404(text_id)
    text.text = data["text"]
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

    return jsonify({"id": text.id, "text": text.text}), 200


# ---------------- DELETE ----------------
@text_bp.route("/<int:text_id>", methods=["DELETE"])
def delete_text(text_id):
    text = Text.query.get_or_404(text_id)
    try:
        db.session.delete(text)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

    return jsonify({"message": "Deleted successfully"}), 200
