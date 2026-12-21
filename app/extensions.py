from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from config import SecretConfig
import warnings

warnings.filterwarnings(
    "ignore",
    message="Using the in-memory storage for tracking rate limits.*",
    category=UserWarning
)
secret_config = SecretConfig()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)