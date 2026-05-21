from flask import Blueprint, flash, redirect, render_template, request, url_for, jsonify
from flask_login import current_user, login_required
from datetime import datetime, timedelta
from sqlalchemy import func

from app import db
from app.forms import RegisterForm, UserForm
from app.models import User, Product, Order, OrderItem, Supplier, Category, Customer

admin_bp = Blueprint('admin', __name__, template_folder='../templates', url_prefix='/admin')


def admin_required(func):
    from functools import wraps

    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('Administrator access is required.', 'danger')
            return redirect(url_for('main.dashboard'))
        return func(*args, **kwargs)

    return wrapper


@admin_bp.route('/users')
@login_required
@admin_required
def list_users():
    users = User.query.order_by(User.username).all()
    return render_template('admin/users.html', title='User Management', users=users)


@admin_bp.route('/users/new', methods=['GET', 'POST'])
@login_required
@admin_required
def create_user():
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(username=form.username.data).first():
            flash('Username already exists.', 'warning')
        else:
            user = User(username=form.username.data, name=form.name.data, role=form.role.data)
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            flash('User created successfully.', 'success')
            return redirect(url_for('admin.list_users'))
    return render_template('admin/user_form.html', title='Add User', form=form)


@admin_bp.route('/users/<int:user_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    form = UserForm(obj=user)
    if form.validate_on_submit():
        if user.username != form.username.data and User.query.filter_by(username=form.username.data).first():
            flash('Username already exists.', 'warning')
        else:
            user.username = form.username.data
            user.name = form.name.data
            user.role = form.role.data
            db.session.commit()
            flash('User updated successfully.', 'success')
            return redirect(url_for('admin.list_users'))
    return render_template('admin/user_form.html', title='Edit User', form=form, user=user)


@admin_bp.route('/users/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.username == current_user.username:
        flash('You cannot delete your own account.', 'warning')
    else:
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully.', 'success')
    return redirect(url_for('admin.list_users'))


@admin_bp.route('/reports')
@login_required
@admin_required
def reports():
    """Generate comprehensive admin reports"""
    now = datetime.utcnow()
    last_7_days = now - timedelta(days=7)
    last_30_days = now - timedelta(days=30)
    
    # Overall Statistics
    total_products = Product.query.count()
    total_suppliers = Supplier.query.count()
    total_categories = Category.query.count()
    total_customers = Customer.query.count()
    total_users = User.query.count()
    
    # Inventory Statistics
    total_inventory = db.session.query(func.sum(Product.quantity)).scalar() or 0
    low_stock_count = Product.query.filter(Product.quantity <= Product.reorder_level).count()
    
    # Orders Statistics
    total_orders = Order.query.count()
    orders_7_days = Order.query.filter(Order.order_date >= last_7_days).count()
    orders_30_days = Order.query.filter(Order.order_date >= last_30_days).count()
    
    # Revenue Statistics
    total_revenue = db.session.query(func.sum(Order.total_amount)).scalar() or 0
    revenue_7_days = db.session.query(func.sum(Order.total_amount)).filter(Order.order_date >= last_7_days).scalar() or 0
    revenue_30_days = db.session.query(func.sum(Order.total_amount)).filter(Order.order_date >= last_30_days).scalar() or 0
    
    # Top Products
    top_products = db.session.query(
        Product.name,
        Product.price,
        func.sum(OrderItem.quantity).label('total_sold')
    ).join(OrderItem).group_by(Product.id).order_by(func.sum(OrderItem.quantity).desc()).limit(5).all()
    
    # Recent Orders
    recent_orders = Order.query.order_by(Order.order_date.desc()).limit(10).all()
    
    # Low Stock Products
    low_stock_products = Product.query.filter(Product.quantity <= Product.reorder_level).all()
    
    report_data = {
        'total_products': total_products,
        'total_suppliers': total_suppliers,
        'total_categories': total_categories,
        'total_customers': total_customers,
        'total_users': total_users,
        'total_inventory': total_inventory,
        'low_stock_count': low_stock_count,
        'total_orders': total_orders,
        'orders_7_days': orders_7_days,
        'orders_30_days': orders_30_days,
        'total_revenue': total_revenue,
        'revenue_7_days': revenue_7_days,
        'revenue_30_days': revenue_30_days,
        'top_products': top_products,
        'recent_orders': recent_orders,
        'low_stock_products': low_stock_products,
        'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    return render_template('admin/reports.html', title='Admin Reports', report=report_data)


@admin_bp.route('/reports/export')
@login_required
@admin_required
def export_report():
    """Export report as JSON"""
    now = datetime.utcnow()
    last_7_days = now - timedelta(days=7)
    last_30_days = now - timedelta(days=30)
    
    report_data = {
        'generated_at': datetime.now().isoformat(),
        'statistics': {
            'total_products': Product.query.count(),
            'total_suppliers': Supplier.query.count(),
            'total_categories': Category.query.count(),
            'total_customers': Customer.query.count(),
            'total_users': User.query.count(),
            'total_inventory': db.session.query(func.sum(Product.quantity)).scalar() or 0,
            'low_stock_count': Product.query.filter(Product.quantity <= Product.reorder_level).count(),
        },
        'orders': {
            'total': Order.query.count(),
            'last_7_days': Order.query.filter(Order.order_date >= last_7_days).count(),
            'last_30_days': Order.query.filter(Order.order_date >= last_30_days).count(),
        },
        'revenue': {
            'total': float(db.session.query(func.sum(Order.total_amount)).scalar() or 0),
            'last_7_days': float(db.session.query(func.sum(Order.total_amount)).filter(Order.order_date >= last_7_days).scalar() or 0),
            'last_30_days': float(db.session.query(func.sum(Order.total_amount)).filter(Order.order_date >= last_30_days).scalar() or 0),
        }
    }
    return jsonify(report_data)


@admin_bp.route('/users/<int:user_id>/reset-password', methods=['POST'])
@login_required
@admin_required
def reset_password(user_id):
    user = User.query.get_or_404(user_id)
    default_password = 'Pass@2026!'
    user.set_password(default_password)
    db.session.commit()
    flash(f"Password reset to {default_password}.", 'success')
    return redirect(url_for('admin.list_users'))
