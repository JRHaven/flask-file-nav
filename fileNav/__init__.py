import pathlib, logging
from flask import Flask

def create_app() -> Flask:
    from fileNav.route import *
    from fileNav.logic import initConfig, readConfig
    from fileNav.model import ServerConfig

    app = Flask(__name__)
    logger = logging.getlogger(__name__)

    # Check if config exists and create it if it doesn't
    configPath = pathlib.Path(__file__).parent.parent / "data/navrc"
    if(not configPath.exists()):
        initConfig()
    config = readConfig()