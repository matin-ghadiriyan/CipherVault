from typing import List
from flask import Blueprint
from .index import main as home
from .auth.log import log as auth_log
from .dashboard.dashboard import dashboard

def main() -> List[Blueprint]:return [home, auth_log, dashboard]
