from flask import Flask
from .config import Config
from .extensions import db, login_manager
from .routes import main
from .auth import auth
from .errors import errors

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(errors)

    with app.app_context():
        db.create_all()

    return app
