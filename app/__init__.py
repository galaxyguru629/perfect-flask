import os
from flask import Flask
from .config import config_by_name
from .extensions import db, migrate, jwt, cors
from .routes import register_routes

def create_app(config_name="development"):
    app = Flask(__name__)
    if config_name == "production":
        env = config_name
    else:
        env = os.environ.get("FLASK_ENV", config_name)  # default to dev
    app.config.from_object(config_by_name[env])
    print("hello", app.config)
    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)

    # Register routes
    register_routes(app)

    # Register CLI commands
    @app.cli.command("create-model")
    def create_model_cmd():
        name = input("Model name: ")
        from .cli import create_model
        create_model(name)

    return app
