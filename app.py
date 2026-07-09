from apps import create_app, login_manager
from apps.models import User
from flask import render_template, request, redirect, url_for, session, jsonify

app = create_app()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- SYSTEM ENTRY GATEWAY ---
@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "1234":
            return redirect(url_for("dashboard_page"))
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)

# --- WORKSPACE DASHBOARD VIEW ---
@app.route("/dashboard")
def dashboard_page():
    return render_template("dashboard.html")

# --- LOGOUT ---
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


from apps.models import db, Quotation, QuotationItem, Customer, Product

@app.route('/quotation')
def quotation_page():
    quotations = Quotation.query.order_by(Quotation.date_created.desc()).all()
    customers = Customer.query.all()
    products = Product.query.all()
    return render_template('quotation.html', quotations=quotations, customers=customers, products=products)

@app.route('/quotation/save', methods=['POST'])
def quotation_save():
    customer_id = request.form.get('customer_id')
    quote_type = request.form.get('quote_type')
    product_ids = request.form.getlist('product_id[]')
    quantities = request.form.getlist('quantity[]')
    unit_prices = request.form.getlist('unit_price[]')
    discounts = request.form.getlist('discount[]')
    with app.app_context():
        total = 0
        q = Quotation(customer_id=customer_id, quote_type=quote_type, status='Draft')
        db.session.add(q)
        db.session.flush()
        for i in range(len(product_ids)):
            qty = int(quantities[i]) if quantities[i] else 1
            price = float(unit_prices[i]) if unit_prices[i] else 0
            disc = float(discounts[i]) if discounts[i] else 0
            line_total = qty * price * (1 - disc/100)
            total += line_total
            item = QuotationItem(quotation_id=q.id, product_id=product_ids[i], quantity=qty, unit_price=price)
            db.session.add(item)
        q.total_amount = total
        db.session.commit()
    return redirect(url_for('quotation_page'))

@app.route('/quotation/status/<int:qid>/<status>')
def quotation_status(qid, status):
    with app.app_context():
        q = Quotation.query.get(qid)
        if q:
            q.status = status
            db.session.commit()
    return redirect(url_for('quotation_page'))

# --- PERSISTENT BULK DELETE TRANSACTION ENGINE ---
@app.route('/quotation/delete-bulk', methods=['POST'])
def delete_bulk_quotation():
    data = request.get_json() or {}
    ids = data.get('ids', [])
    
    with app.app_context():
        try:
            for q_id in ids:
                # 1. Delete associated child items first to clear Foreign Key constraints
                QuotationItem.query.filter_by(quotation_id=int(q_id)).delete()
                
                # 2. Now safely delete the parent quotation row
                quote = Quotation.query.get(int(q_id))
                if quote:
                    db.session.delete(quote)
                    
            db.session.commit()
            return jsonify({"status": "success"}), 200
        except Exception as e:
            db.session.rollback()
            return jsonify({"status": "error", "message": str(e)}), 500
    
if __name__ == '__main__':
    app.run(debug=True)