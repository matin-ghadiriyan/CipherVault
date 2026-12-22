from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from config import SecretConfig
from flask_wtf.csrf import CSRFProtect
from flask_migrate import Migrate
from flask_login import LoginManager

login_manager = LoginManager()
migrate = Migrate()
csrf = CSRFProtect()
secret_config = SecretConfig()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)