from flask import Blueprint, render_template, redirect, url_for
from werkzeug.wrappers.response import Response
from flask_login import current_user
from ..extensions import limiter

main = Blueprint('main', __name__)

@main.route('/')
@limiter.limit("60 per minute")
def index() -> str | Response:
    if current_user.is_authenticated:
        return redirect(url_for('log.login')) if current_user.is_authenticated else render_template('dashboard/dashboard.html', user=current_user)
    return render_template('index.html')