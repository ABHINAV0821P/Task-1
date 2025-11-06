from flask import Flask
from app.models import db
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    # Enable Cross-Origin Resource Sharing
    CORS(app)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

    from app.routes.tasks import tasks_bp
    from app.routes.comments import comments_bp
    app.register_blueprint(tasks_bp)
    app.register_blueprint(comments_bp)

    return app