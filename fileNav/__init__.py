import pathlib
from flask import Flask

def create_app() -> Flask:
    from fileNav.route import *

    app = Flask(__name__)