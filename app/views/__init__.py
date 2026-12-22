from typing import List
from flask import Blueprint
from .index import main as home

def main() -> List[Blueprint]:return [home]