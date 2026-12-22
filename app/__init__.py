from flask import Flask, render_template, Blueprint, request, jsonify, Response
from werkzeug.exceptions import HTTPException
from typing import Callable, Type
from config import Config

class AppFlask():
    def __init__(self, config_name:Type[Config]) -> None:
        self.app = Flask(__name__)
        self._config_name = config_name

        # --- add the config
        self.app.config.from_object(self._config_name)

        # --- blueprint --- 
        from .views import main as main_blueprint
        self._add_blueprint(main_blueprint)

        # --- error handlers ---
        for status in (404, 400, 403, 401):self._add_error_handler(status)

        # --- init the limit ---
        from .extensions import limiter
        limiter.init_app(self.app)

        # --- init the csrf ---
        from .extensions import csrf
        csrf.init_app(self.app)
        
    def _add_blueprint(self, blueprint:Callable[[], list[Blueprint]]) -> None:
        for bp in blueprint():self.app.register_blueprint(bp)
    def _add_error_handler(self, status:int) -> None:
        @self.app.errorhandler(status)
        def handle_error(error:HTTPException) -> tuple[Response, int] | tuple[str, int]:
            if request.method == 'GET':return render_template(f'errors/{status}.html'), status
            else:return jsonify(
                    {
                        "success": False,
                        "error": {
                            "code": status,
                            "message": error.description
                        }
                    }
                ), status
    def main(self) -> Flask:return self.app

App = AppFlask