from flask import Blueprint, render_template
from ..extensions import limiter

main = Blueprint('main', __name__)

@main.route('/')
@limiter.limit("60 per minute")
def index() -> str:return render_template('index.html')