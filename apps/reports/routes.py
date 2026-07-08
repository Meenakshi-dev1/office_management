from flask import Blueprint, render_template

reports_bp = Blueprint('reports', __name__)

@reports_bp.route('/reports')
def reports_panel():
    return "<h1>Outstanding Liabilities and Valuation Dashboards (Teammate C)</h1>"