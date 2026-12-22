from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from config import SecretConfig
from flask_wtf.csrf import CSRFProtect
from .security.password import Password

csrf = CSRFProtect()
secret_config = SecretConfig()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)
password = Password()