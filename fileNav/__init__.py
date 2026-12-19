import pathlib, logging
from flask import Flask

def create_app() -> Flask:
    from fileNav.route import main
    from fileNav.logic import initConfig, readConfig
    from fileNav.model import ServerConfig

    app = Flask(__name__)
    logger = logging.getLogger(__name__)

    # Check if config exists and create it if it doesn't
    configPath = pathlib.Path(__file__).parent.parent / "data/navrc"
    if(not configPath.exists()):
        initConfig()
    config = readConfig()
    app.config["CONFIGS"] = config

    app.register_blueprint(main)
    return app