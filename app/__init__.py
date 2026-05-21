from flask import Flask, render_template
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

from config import DevelopmentConfig

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'warning'


def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from app.routes.auth import auth_bp
    from app.routes.main import main_bp
    from app.routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)

    from app.models import User, Category, Supplier, Product, Order, OrderItem, Customer

    with app.app_context():
        db.create_all()

    def seed_default_data():
        if User.query.count() == 0:
            admin = User(username='admin', name='Admin User', role='admin')
            admin.set_password('Pass@2026!')
            basic = User(username='basic', name='Basic Staff', role='basic')
            basic.set_password('Pass@2026!')
            db.session.add_all([admin, basic])

        if Category.query.count() == 0:
            categories = [
                Category(name='Stationery', description='Paper, ink, pens and office supplies.'),
                Category(name='Electronics', description='Accessories and devices for the warehouse.')
            ]
            db.session.add_all(categories)

        if Supplier.query.count() == 0:
            suppliers = [
                Supplier(name='Alpha Supplies', contact='Sana Karia', email='sana@alpha.com', address='Port Moresby'),
                Supplier(name='Pacific Traders', contact='Moses Taur', email='moses@pacific.com', address='Downtown Port Moresby')
            ]
            db.session.add_all(suppliers)

        if Product.query.count() == 0 and Category.query.count() and Supplier.query.count():
            stationery = Category.query.filter_by(name='Stationery').first()
            electronics = Category.query.filter_by(name='Electronics').first()
            alpha = Supplier.query.filter_by(name='Alpha Supplies').first()
            pacific = Supplier.query.filter_by(name='Pacific Traders').first()
            products = [
                Product(name='Office Paper Pack', description='A4 paper pack for invoices and printouts.', price=12.50, quantity=120, reorder_level=10, category_id=stationery.id, supplier_id=alpha.id),
                Product(name='Wireless Mouse', description='Bluetooth mouse for staff computers.', price=18.99, quantity=45, reorder_level=8, category_id=electronics.id, supplier_id=pacific.id)
            ]
            db.session.add_all(products)

        if Customer.query.count() == 0:
            customers = [
                Customer(name='John Smith', email='john.smith@example.com', phone='555-0101', address='123 Main St', city='Port Moresby', postal_code='12345'),
                Customer(name='Jane Doe', email='jane.doe@example.com', phone='555-0102', address='456 Oak Ave', city='Port Moresby', postal_code='12346')
            ]
            db.session.add_all(customers)

        db.session.commit()

    with app.app_context():
        try:
            seed_default_data()
        except Exception:
            db.session.rollback()

    @app.errorhandler(403)
    def forbidden(error):
        return render_template('errors/403.html'), 403

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        return render_template('errors/500.html'), 500

    return app
