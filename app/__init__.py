from flask import Flask 
import os
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    
    app = Flask(__name__)
    
    
    base = os.path.abspath(os.path.dirname(__file__))
    print(base)
    db_path = os.path.join(base[:-3], 'instance', 'login.db')
    db_path = db_path.replace('\\','/')
    app.config['SECRET_KEY'] = 'your_secret_key_change_in_production' 
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False 
    
    
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
    
    
    login_manager = LoginManager()
    login_manager.login_view = 'auth.user_login'
    login_manager.init_app(app)
    
       
    from .models import User
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    
    from .routes import main
    
    app.register_blueprint(main)
    
    
    from .auth import auth
    
    app.register_blueprint(auth)
    
    return app


    
    