from .exceptions import YourDataIsDuplicated, YourPassswordIsNotCorrect, YourEmailIsNotCorrect
from flask import Flask, render_template, Blueprint, request, jsonify, Response
from .extensions import limiter, csrf, migrate, login_manager
from werkzeug.exceptions import HTTPException
from typing import Callable, Type
from .database import db, User
from config import Config

class AppFlask():
    def __init__(self, config_name:Type[Config]) -> None:
        self.app = Flask(__name__)
        self._config_name = config_name
        self.app.config.from_object(self._config_name)

        # --- blueprint --- 
        from .views import main as main_blueprint
        self._add_blueprint(main_blueprint)

        for status in (404, 400, 403, 401, YourDataIsDuplicated, YourPassswordIsNotCorrect, YourEmailIsNotCorrect):
            self._add_error_handler(status)   
        limiter.init_app(self.app)
        csrf.init_app(self.app)
        db.init_app(self.app)
        migrate.init_app(self.app, db)
        login_manager.init_app(self.app)

        @login_manager.user_loader
        def load_user(user_id:int) -> User:return User.query.get(user_id)
        
    def _add_blueprint(self, blueprint:Callable[[], list[Blueprint]]) -> None:
        for bp in blueprint():self.app.register_blueprint(bp)
    def _add_error_handler(self, status:Type[Exception] | int) -> None:
        @self.app.errorhandler(status)
        def handle_error(error:HTTPException) -> tuple[Response, int] | tuple[str, int]:
            if request.method == 'GET':return render_template(f'errors/{status}.html'), (status if isinstance(status, int) else 500)
            else:return jsonify(
                    {
                        "success": False,
                        "error": {
                            "code": status,
                            "message": error.description
                        }
                    }
                ), (status if isinstance(status, int) else 500)
    def main(self) -> Flask:return self.app

App = AppFlask