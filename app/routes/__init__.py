from flask import Blueprint
from .auth import auth_bp
from .user import user_bp
from .text import text_bp

def register_routes(app):
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/users")
    app.register_blueprint(text_bp, url_prefix="/api/text")
