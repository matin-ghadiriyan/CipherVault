from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import current_user, logout_user, login_required
from ...auth import RegisterForm, LoginForm, Service
from werkzeug.wrappers.response import Response
from ...extensions import limiter
from ...i18n import t

log = Blueprint('log', __name__)


@log.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute")
def login() -> str | Response:
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard_view'))

    form = LoginForm()

    if form.validate_on_submit():
        Service(
            email=form.email.data,
            password=form.password.data
        ).login()
        flash(t("flash.login_success"), "success")
        return redirect(url_for('dashboard.dashboard_view'))

    if request.method == "POST" and not form.validate():
        flash(t("flash.form_error"), "error")

    return render_template("auth/login.html", form=form)


@log.route("/register", methods=["GET", "POST"])
@limiter.limit("5 per minute")
def register() -> str | Response:
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard_view'))

    form = RegisterForm()

    if form.validate_on_submit():
        Service(
            username=form.username.data,
            password=form.password.data,
            email=form.email.data
        ).register()
        flash(t("flash.register_success"), "success")
        return redirect(url_for('dashboard.dashboard_view'))

    if request.method == "POST" and not form.validate():
        flash(t("flash.form_error"), "error")

    return render_template("auth/register.html", form=form)


@log.route("/logout", methods=["GET"])
@limiter.limit("5 per minute")
@login_required
def logout() -> Response:
    logout_user()
    return redirect(url_for('log.login'))
