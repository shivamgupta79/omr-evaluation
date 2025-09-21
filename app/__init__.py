import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # Ensure folders exist
    os.makedirs(os.path.join(os.getcwd(), "uploads"), exist_ok=True)
    os.makedirs(os.path.join(os.getcwd(), "answer_keys"), exist_ok=True)
    os.makedirs(os.path.join(os.getcwd(), "database"), exist_ok=True)

    # Database URI absolute path
    db_path = os.path.join(os.getcwd(), "database", "db.sqlite3")
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), "uploads")
    app.config['ANSWER_KEY_FOLDER'] = os.path.join(os.getcwd(), "answer_keys")

    db.init_app(app)

    from .routes.main import main_bp
    from .routes.omr_routes import omr_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(omr_bp, url_prefix='/omr')

    with app.app_context():
        db.create_all()

    return app
