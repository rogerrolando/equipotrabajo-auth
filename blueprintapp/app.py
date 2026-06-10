from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_equipo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'admin'  # si quieres Cámbialo por una clave secreta

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    login_manager.login_view = 'bp_auth.login'
    login_manager.login_message = 'Por favor, inicia sesión para acceder a esta página.'
    login_manager.login_message_category = 'info'

    # Importar modelos para que Flask-Migrate los detecte
    from blueprintapp.miembros import models
    from blueprintapp.tareas import models
    from blueprintapp.auth.models import User

    # Importar blueprints
    from blueprintapp.core.routes import bp_core
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.tareas.routes import bp_tarea
    from blueprintapp.auth.routes import bp_auth

    # Registrar blueprints
    app.register_blueprint(bp_core, url_prefix='/')
    app.register_blueprint(bp_miembro, url_prefix='/miembros')
    app.register_blueprint(bp_tarea, url_prefix='/tareas')
    app.register_blueprint(bp_auth, url_prefix='/auth')

    return app

@login_manager.user_loader
def load_user(user_id):
    from blueprintapp.auth.models import User
    return User.query.get(int(user_id))