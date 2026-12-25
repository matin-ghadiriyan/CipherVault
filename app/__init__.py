from .exceptions import YourDataIsDuplicated, YourPasswordIsNotCorrect, YourEmailIsNotCorrect, YourDataIsNone
from flask import Flask, render_template, Blueprint, Response, g, request
from .exceptions import YourDataIsDuplicated, YourPasswordIsNotCorrect, YourEmailIsNotCorrect, YourDataIsNone
from .extensions import limiter, csrf, migrate, login_manager
from .i18n import DEFAULT_LANGUAGE, LANGUAGE_COOKIE, LANGUAGE_COOKIE_MAX_AGE, LANGUAGE_CODES, get_locale, gettext
from werkzeug.exceptions import HTTPException
from typing import Callable, Type
from .database import db, User
from config import Config

ERROR_TEMPLATES: dict[Type[Exception] | int, str] = {
    404: "errors/404.html",
    400: "errors/400.html",
    403: "errors/403.html",
    401: "errors/401.html",
    YourDataIsDuplicated: "errors/duplicated.html",
    YourPasswordIsNotCorrect: "errors/password-incorrect.html",
    YourEmailIsNotCorrect: "errors/email-incorrect.html",
    YourDataIsNone: "errors/data-none.html",
}

class AppFlask():
    def __init__(self, config_name:Type[Config]) -> None:
        self.app = Flask(__name__)
        self._config_name = config_name
        self.app.config.from_object(self._config_name)

        # --- blueprint --- 
        from .views import main as main_blueprint
        self._add_blueprint(main_blueprint)

        for status, template in ERROR_TEMPLATES.items():
            self._add_error_handler(status, template)
        limiter.init_app(self.app)
        csrf.init_app(self.app)
        db.init_app(self.app)
        migrate.init_app(self.app, db)
        login_manager.init_app(self.app)
        login_manager.login_view = 'log.login'
        with self.app.app_context():db.create_all()

        @login_manager.user_loader
        def load_user(user_id:int) -> User | None:return db.session.get(User, int(user_id))

        self.app.jinja_env.globals["t"] = gettext
        self.app.before_request(self._set_language)
        self.app.after_request(self._remember_language)
        self.app.context_processor(self._inject_i18n)

    def _set_language(self) -> None:
        g.lang = get_locale()
        g.lang_dir = "rtl" if g.lang == "fa" else "ltr"

    def _remember_language(self, response: Response) -> Response:
        requested = request.args.get("lang")
        if requested in LANGUAGE_CODES:
            response.set_cookie(
                LANGUAGE_COOKIE,
                requested,
                max_age=LANGUAGE_COOKIE_MAX_AGE,
                samesite="Lax",
                path="/",
            )
        return response

    def _inject_i18n(self) -> dict[str, object]:
        return {
            "t": gettext,
            "lang": getattr(g, "lang", DEFAULT_LANGUAGE),
            "lang_dir": getattr(g, "lang_dir", "rtl"),
        }

    def _add_blueprint(self, blueprint:Callable[[], list[Blueprint]]) -> None:
        for bp in blueprint():self.app.register_blueprint(bp)
    def _add_error_handler(self, status:Type[Exception] | int, template:str) -> None:
        code:int = status if isinstance(status, int) else 500

        @self.app.errorhandler(status)
        def handle_error(error:HTTPException, _template:str=template, _code:int=code) -> tuple[Response, int] | tuple[str, int]:return render_template(_template), _code
    def main(self) -> Flask:return self.app

App = AppFlask
