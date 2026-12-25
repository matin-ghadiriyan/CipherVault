from flask import blueprints, render_template
from flask_login import current_user

dashboard = blueprints.Blueprint('dashboard', __name__)

@dashboard.route('/dashboard')
def dashboard_view():
    return render_template('dashboard/dashboard.html', user=current_user)