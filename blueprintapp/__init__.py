from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
#from config import Config  # Opcional, podemos definir configuración aquí mismo

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///equipotrabajo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'clave-secreta-para-sesiones'

    db.init_app(app)
    migrate.init_app(app, db)

    # Registrar blueprints
    from blueprintapp.core import bp as core_bp
    app.register_blueprint(core_bp, url_prefix='/')

    from blueprintapp.miembros import bp as miembros_bp
    app.register_blueprint(miembros_bp, url_prefix='/miembros')

    from blueprintapp.tareas import bp as tareas_bp
    app.register_blueprint(tareas_bp, url_prefix='/tareas')

    return app