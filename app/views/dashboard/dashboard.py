from flask_login import current_user, login_required
from flask import Blueprint, render_template
from ...extensions import limiter, project

dashboard = Blueprint('dashboard', __name__)

@dashboard.route('/dashboard')
@limiter.limit("10 per minute")
@login_required
def dashboard_view():
    return render_template('dashboard/dashboard.html', user=current_user, projects=len(project.get_project_list(current_user.id)))
