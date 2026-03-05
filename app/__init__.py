import pymysql
from flask import Flask
from .extensions import db, login_manager, admin, migrate
from .models import User
from .admin import configuracion_admin

pymysql.install_as_MySQLdb()

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    db.init_app(app)
    login_manager.init_app(app)
    admin.init_app(app)
    migrate.init_app(app, db)

    configuracion_admin()

    from .auth import auth_bp
    app.register_blueprint(auth_bp)

    return app