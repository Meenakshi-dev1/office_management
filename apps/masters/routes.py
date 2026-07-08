from flask import Blueprint, render_template, request, redirect, url_for, flash
from apps.models import db, Bank, Customer, Vendor, Product

masters_bp = Blueprint('masters', __name__)

@masters_bp.route('/masters')
def masters_panel():
    return render_template('masters.html')

@masters_bp.route('/add_bank', methods=['POST'])
def add_bank():
    name = request.form.get('account_name')
    num = request.form.get('account_number')
    bal = float(request.form.get('opening_balance', 0.0))
    try:
        new_bank = Bank(account_name=name, account_number=num, opening_balance=bal, current_balance=bal)
        db.session.add(new_bank)
        db.session.commit()
        flash('Bank account successfully logged!', 'success')
    except Exception:
        db.session.rollback()
        flash('Error saving bank account. Duplicate details detected.', 'error')
    return redirect(url_for('masters.masters_panel'))

@masters_bp.route('/add_customer', methods=['POST'])
def add_customer():
    name = request.form.get('name')
    contact = request.form.get('contact')
    limit = float(request.form.get('credit_limit', 0.0))
    
    new_customer = Customer(name=name, contact=contact, credit_limit=limit)
    db.session.add(new_customer)
    db.session.commit()
    flash(f'Customer "{name}" saved successfully.', 'success')
    return redirect(url_for('masters.masters_panel'))

@masters_bp.route('/add_vendor', methods=['POST'])
def add_vendor():
    name = request.form.get('name')
    contact = request.form.get('contact')
    
    new_vendor = Vendor(name=name, contact=contact)
    db.session.add(new_vendor)
    db.session.commit()
    flash(f'Vendor "{name}" recorded successfully.', 'success')
    return redirect(url_for('masters.masters_panel'))

@masters_bp.route('/add_product', methods=['POST'])
def add_product():
    name = request.form.get('name')
    price = float(request.form.get('base_price', 0.0))
    desc = request.form.get('description')
    
    new_product = Product(name=name, base_price=price, description=desc)
    db.session.add(new_product)
    db.session.commit()
    flash(f'Product model "{name}" logged into catalog.', 'success')
    return redirect(url_for('masters.masters_panel'))