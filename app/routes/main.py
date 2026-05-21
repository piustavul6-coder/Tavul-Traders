from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app import db
from app.forms import CategoryForm, OrderForm, ProductForm, SupplierForm, CustomerForm
from app.models import Category, Order, OrderItem, Product, Supplier, User, Customer

main_bp = Blueprint('main', __name__, template_folder='../templates', url_prefix='')


def admin_required(func):
    from functools import wraps

    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('Administrator access is required.', 'danger')
            return redirect(url_for('main.dashboard'))
        return func(*args, **kwargs)

    return wrapper


@main_bp.route('/')
def home():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))


@main_bp.route('/dashboard')
@login_required
def dashboard():
    products = Product.query.order_by(Product.name).all()
    low_stock = [product for product in products if product.is_low_stock()]
    orders = Order.query.order_by(Order.order_date.desc()).limit(5).all()
    total_inventory = sum(product.quantity for product in products)
    total_products = len(products)
    total_suppliers = Supplier.query.count()
    total_orders = Order.query.count()
    return render_template(
        'main/dashboard.html',
        title='Dashboard',
        low_stock=low_stock,
        orders=orders,
        total_inventory=total_inventory,
        total_products=total_products,
        total_suppliers=total_suppliers,
        total_orders=total_orders,
    )


@main_bp.route('/products')
@login_required
def list_products():
    products = Product.query.order_by(Product.name).all()
    return render_template('main/products.html', title='Products', products=products)


@main_bp.route('/products/new', methods=['GET', 'POST'])
@login_required
@admin_required
def create_product():
    form = ProductForm()
    form.category_id.choices = [(c.id, c.name) for c in Category.query.order_by(Category.name)]
    form.supplier_id.choices = [(s.id, s.name) for s in Supplier.query.order_by(Supplier.name)]

    if form.validate_on_submit():
        product = Product(
            name=form.name.data,
            description=form.description.data,
            price=float(form.price.data),
            quantity=form.quantity.data,
            reorder_level=form.reorder_level.data,
            category_id=form.category_id.data,
            supplier_id=form.supplier_id.data,
        )
        db.session.add(product)
        db.session.commit()
        flash('Product created successfully.', 'success')
        return redirect(url_for('main.list_products'))

    return render_template('main/product_form.html', title='Add Product', form=form)


@main_bp.route('/products/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_product(product_id):
    product = Product.query.get_or_404(product_id)
    form = ProductForm(obj=product)
    form.category_id.choices = [(c.id, c.name) for c in Category.query.order_by(Category.name)]
    form.supplier_id.choices = [(s.id, s.name) for s in Supplier.query.order_by(Supplier.name)]

    if form.validate_on_submit():
        product.name = form.name.data
        product.description = form.description.data
        product.price = float(form.price.data)
        product.quantity = form.quantity.data
        product.reorder_level = form.reorder_level.data
        product.category_id = form.category_id.data
        product.supplier_id = form.supplier_id.data
        db.session.commit()
        flash('Product updated successfully.', 'success')
        return redirect(url_for('main.list_products'))

    return render_template('main/product_form.html', title='Edit Product', form=form, product=product)


@main_bp.route('/products/<int:product_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted successfully.', 'success')
    return redirect(url_for('main.list_products'))


@main_bp.route('/suppliers')
@login_required
def list_suppliers():
    suppliers = Supplier.query.order_by(Supplier.name).all()
    return render_template('main/suppliers.html', title='Suppliers', suppliers=suppliers)


@main_bp.route('/suppliers/new', methods=['GET', 'POST'])
@login_required
@admin_required
def create_supplier():
    form = SupplierForm()
    if form.validate_on_submit():
        supplier = Supplier(
            name=form.name.data,
            contact=form.contact.data,
            email=form.email.data,
            address=form.address.data,
        )
        db.session.add(supplier)
        db.session.commit()
        flash('Supplier created successfully.', 'success')
        return redirect(url_for('main.list_suppliers'))
    return render_template('main/supplier_form.html', title='Add Supplier', form=form)


@main_bp.route('/suppliers/<int:supplier_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    form = SupplierForm(obj=supplier)
    if form.validate_on_submit():
        supplier.name = form.name.data
        supplier.contact = form.contact.data
        supplier.email = form.email.data
        supplier.address = form.address.data
        db.session.commit()
        flash('Supplier updated successfully.', 'success')
        return redirect(url_for('main.list_suppliers'))
    return render_template('main/supplier_form.html', title='Edit Supplier', form=form)


@main_bp.route('/suppliers/<int:supplier_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    db.session.delete(supplier)
    db.session.commit()
    flash('Supplier deleted successfully.', 'success')
    return redirect(url_for('main.list_suppliers'))


@main_bp.route('/categories')
@login_required
def list_categories():
    categories = Category.query.order_by(Category.name).all()
    return render_template('main/categories.html', title='Categories', categories=categories)


@main_bp.route('/categories/new', methods=['GET', 'POST'])
@login_required
@admin_required
def create_category():
    form = CategoryForm()
    if form.validate_on_submit():
        category = Category(name=form.name.data, description=form.description.data)
        db.session.add(category)
        db.session.commit()
        flash('Category added successfully.', 'success')
        return redirect(url_for('main.list_categories'))
    return render_template('main/category_form.html', title='Add Category', form=form)


@main_bp.route('/categories/<int:category_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_category(category_id):
    category = Category.query.get_or_404(category_id)
    form = CategoryForm(obj=category)
    if form.validate_on_submit():
        category.name = form.name.data
        category.description = form.description.data
        db.session.commit()
        flash('Category updated successfully.', 'success')
        return redirect(url_for('main.list_categories'))
    return render_template('main/category_form.html', title='Edit Category', form=form)


@main_bp.route('/categories/<int:category_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_category(category_id):
    category = Category.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()
    flash('Category deleted successfully.', 'success')
    return redirect(url_for('main.list_categories'))


@main_bp.route('/orders')
@login_required
def list_orders():
    orders = Order.query.order_by(Order.order_date.desc()).all()
    return render_template('main/orders.html', title='Orders', orders=orders)


@main_bp.route('/orders/new', methods=['GET', 'POST'])
@login_required
def create_order():
    form = OrderForm()
    form.user_id.choices = [(u.id, u.name) for u in User.query.order_by(User.name)]
    form.items.choices = [(p.id, p.name) for p in Product.query.order_by(Product.name)]

    if form.validate_on_submit():
        product = Product.query.get(form.items.data)
        if not product or form.quantity.data > product.quantity:
            flash('Selected product is unavailable or insufficient stock.', 'danger')
        else:
            order = Order(user_id=form.user_id.data, status='completed')
            order_item = OrderItem(
                product_id=product.id,
                quantity=form.quantity.data,
                price=product.price,
            )
            order.items.append(order_item)
            order.calculate_total()
            product.update_stock(-form.quantity.data)
            db.session.add(order)
            db.session.commit()
            flash('Order placed successfully and stock updated.', 'success')
            return redirect(url_for('main.list_orders'))
    return render_template('main/order_form.html', title='New Order', form=form)


@main_bp.route('/orders/<int:order_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_order(order_id):
    order = Order.query.get_or_404(order_id)
    if request.method == 'POST':
        new_status = request.form.get('status')
        if new_status in ['pending', 'completed', 'cancelled']:
            order.status = new_status
            db.session.commit()
            flash('Order status updated successfully.', 'success')
        return redirect(url_for('main.list_orders'))
    return render_template('main/order_edit.html', title='Edit Order', order=order)


@main_bp.route('/orders/<int:order_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_order(order_id):
    order = Order.query.get_or_404(order_id)
    # Restore stock
    for item in order.items:
        item.product.update_stock(item.quantity)
    db.session.delete(order)
    db.session.commit()
    flash('Order deleted successfully and stock restored.', 'success')
    return redirect(url_for('main.list_orders'))


@main_bp.route('/customers')
@login_required
def list_customers():
    customers = Customer.query.order_by(Customer.name).all()
    return render_template('main/customers.html', title='Customers', customers=customers)


@main_bp.route('/customers/new', methods=['GET', 'POST'])
@login_required
@admin_required
def create_customer():
    form = CustomerForm()
    if form.validate_on_submit():
        customer = Customer(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            address=form.address.data,
            city=form.city.data,
            postal_code=form.postal_code.data,
        )
        db.session.add(customer)
        db.session.commit()
        flash('Customer added successfully.', 'success')
        return redirect(url_for('main.list_customers'))
    return render_template('main/customer_form.html', title='Add Customer', form=form)


@main_bp.route('/customers/<int:customer_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    form = CustomerForm(obj=customer)
    if form.validate_on_submit():
        customer.name = form.name.data
        customer.email = form.email.data
        customer.phone = form.phone.data
        customer.address = form.address.data
        customer.city = form.city.data
        customer.postal_code = form.postal_code.data
        db.session.commit()
        flash('Customer updated successfully.', 'success')
        return redirect(url_for('main.list_customers'))
    return render_template('main/customer_form.html', title='Edit Customer', form=form, customer=customer)


@main_bp.route('/customers/<int:customer_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    db.session.delete(customer)
    db.session.commit()
    flash('Customer deleted successfully.', 'success')
    return redirect(url_for('main.list_customers'))


@main_bp.route('/docs')
@login_required
def docs():
    return render_template('main/docs.html', title='Documentation')


@main_bp.route('/developers')
@login_required
def developers():
    return render_template('main/developers.html', title='Developers')
