from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_jwt_extended import JWTManager
import os

db = SQLAlchemy()
login_manager = LoginManager()
jwt = JWTManager()

def create_app():

    app = Flask(__name__)    
    app.config.from_object('config.Config')
    app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'your-secret-key-here')
    db.init_app(app)
    login_manager.init_app(app)
    jwt.init_app(app)
    login_manager.login_view = 'auth.login'

    @login_manager.user_loader
    def load_user(idUser):
        from .models.users import User
        return User.query.get(int(idUser))

    # Register blueprints
    from app.routes import (
      auth,  users_route, perfil_routes, publicacion_routes, etiquetas

    )

    app.register_blueprint(auth.bp)
    app.register_blueprint(users_route.bp)
    app.register_blueprint(perfil_routes.bp)
    app.register_blueprint(publicacion_routes.bp)
    app.register_blueprint(etiquetas.bp)
 

    @app.errorhandler(Exception)
    
    def handle_error(e):
        print(f"An error occurred: {str(e)}")
        return {"error": str(e)}, 500

    return app