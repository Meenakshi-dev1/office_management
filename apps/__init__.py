import os
from flask import Flask
from apps.models import db
from flask_login import LoginManager

login_manager = LoginManager()

def create_app():
    # Dynamically find the absolute path of the root 'officemanagement' directory
    apps_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(apps_dir)

    app = Flask(__name__, 
                template_folder=os.path.join(root_dir, 'templates'), 
                static_folder=os.path.join(root_dir, 'static'))
    
    app.config['SECRET_KEY'] = 'dev_secret_key_for_boss_erp'
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(root_dir, 'flask_erp.db')}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)

    # Registering Blueprints
    from apps.masters.routes import masters_bp
    from apps.transactions.routes import transactions_bp
    from apps.reports.routes import reports_bp

    app.register_blueprint(masters_bp)
    app.register_blueprint(transactions_bp)
    app.register_blueprint(reports_bp)

    with app.app_context():
        db.create_all()

    return app