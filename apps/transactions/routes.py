from flask import Blueprint, render_template

transactions_bp = Blueprint('transactions', __name__)

@transactions_bp.route('/transactions')
def transactions_panel():
    return "<h1>Quotations, Invoices, Purchases, and Returns Workspace (Teammate B)</h1>"