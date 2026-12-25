from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import current_user, logout_user, login_required
from ...auth import RegisterForm, LoginForm, Service

log = Blueprint('log', __name__)


@log.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard_view'))

    form = LoginForm()

    if form.validate_on_submit():
        Service(
            email=form.email.data,
            password=form.password.data
        ).login()
        flash("خوش آمدید!", "success")
        return redirect(url_for('dashboard.dashboard_view'))
    else:flash(form.errors, "error")

    if request.method == "POST" and not form.validate():
        flash("لطفاً اطلاعات وارد شده را بررسی کنید.", "error")

    return render_template("auth/login.html", form=form)


@log.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard_view'))

    form = RegisterForm()

    if form.validate_on_submit():
        Service(
            username=form.username.data,
            password=form.password.data,
            email=form.email.data
        ).register()
        flash("ثبت نام شما انجام شد. خوش آمدید!", "success")
        return redirect(url_for('dashboard.dashboard_view'))
    else:flash(form.errors, "error")

    if request.method == "POST" and not form.validate():
        flash("لطفاً فیلدهای فرم را بررسی و دوباره تلاش کنید.", "error")

    return render_template("auth/register.html", form=form)


@log.route("/logout", methods=["GET"])
@login_required
def logout():
    logout_user()
    return redirect(url_for('log.login'))
