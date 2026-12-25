from flask import Blueprint, render_template, redirect, url_for, request
from werkzeug.wrappers.response import Response
from flask_login import current_user
from ..extensions import limiter
from ..i18n import DEFAULT_LANGUAGE, LANGUAGE_COOKIE, LANGUAGE_COOKIE_MAX_AGE, LANGUAGE_CODES

main = Blueprint('main', __name__)

@main.route('/')
@limiter.limit("60 per minute")
def index() -> str | Response:
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard_view'))
    return render_template('index.html')

@main.route("/language/<lang>")
def set_language(lang: str) -> Response:
    if lang not in LANGUAGE_CODES:
        lang = DEFAULT_LANGUAGE
    target = request.args.get("next") or request.path
    if not target.startswith("/") or target.startswith("//"):
        target = url_for("main.index")
    response = redirect(target)
    response.set_cookie(
        LANGUAGE_COOKIE,
        lang,
        max_age=LANGUAGE_COOKIE_MAX_AGE,
        samesite="Lax",
        path="/",
    )
    return response
