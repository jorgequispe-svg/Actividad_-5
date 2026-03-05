from .extensions import admin
from .models import User
from flask_admin.contrib.sqla import ModelView


def configuracion_admin():
    admin.add_view(ModelView(User, db.session))
    