from flask import blueprints, render_template
from flask_login import current_user, login_required
from ...extensions import limiter

dashboard = blueprints.Blueprint('dashboard', __name__)

@dashboard.route('/dashboard')
@limiter.limit("10 per minute")
@login_required
def dashboard_view():
    return render_template('dashboard/dashboard.html', user=current_user)
