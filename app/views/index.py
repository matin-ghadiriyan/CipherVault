from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user
from ..extensions import limiter

main = Blueprint('main', __name__)

@main.route('/')
@limiter.limit("60 per minute")
def index() -> str:
    if current_user.is_authenticated:
        return redirect(url_for('log.login')) if False else render_template('dashboard/dashboard.html', user=current_user)
    return render_template('index.html')