import pathlib, logging
from flask import Flask, render_template

def create_app() -> Flask:
    from fileNav.route import main
    from fileNav.srvRoute import srvRoute
    from fileNav.logic import initConfig, readConfig
    from fileNav.model import ServerConfig
    from fileNav.ReadException import ReadException

    app = Flask(__name__)
    logger = logging.getLogger(__name__)

    @app.errorhandler(404)
    def notFound(err):
        return (render_template("notFound.jinja", errinfo=err), 404)

    @app.errorhandler(500)
    def serverErr(err):
        return (render_template("srverr.jinja", errinfo=err, errcode=500), 500)

    # Check if config exists and create it if it doesn't
    try:
        configPath = pathlib.Path(__file__).parent.parent / "data/navrc"
        if(not configPath.exists()):
            initConfig()
        config = readConfig()
        app.config["CONFIGS"] = config
    except ReadException as e:
        logger.error(f"Fatal error while parsing configs:\n{e.msg}")
        exit(e.code)
    
    # Create association dictionary
    FILE_ASSOCIATION = {
        "":"empty.png",
        "appimage":"binary.png",
        "bmp":"image.png",
        "c":"code.png",
        "class":"binary.png",
        "com":"binary.png",
        "cpp":"code.png",
        "cs":"code.png",
        "css":"css.png",
        "deb":"deb.png",
        "dll":"binary.png",
        "doc":"rich-text.png",
        "docx":"rich-text.png",
        "exe":"binary.png",
        "gz":"archive.png",
        "ico":"image.png",
        "jpg":"image.png",
        "jpeg":"image.png",
        "htm":"html.png",
        "html":"html.png",
        "jar":"java-pkg.png",
        "java":"java.png",
        "js":"javascript.png",
        "mkv":"video.png",
        "mov":"video.png",
        "mp3":"music.png",
        "mp4":"video.png",
        "mscz":"music.png",
        "msi":"binary.png",
        "o":"binary.png",
        "odp":"presentation.png",
        "ods":"spreadsheet.png",
        "odt":"rich-text.png",
        "ogg":"music.png",
        "pdf":"pdf.png",
        "php":"php.png",
        "png":"image.png",
        "ppt":"presentation.png",
        "pptx":"presentation.png",
        "py":"python.png",
        "pyc":"binary.png",
        "rpm":"archive.png",
        "svg":"image.png",
        "tar":"archive.png",
        "txt":"text.png",
        "vob":"video.png",
        "wav":"music.png",
        "webm":"music.png",
        "xls":"spreadsheet.png",
        "xlsx":"spreadsheet.png",
        "xz":"archive.png"
    }
    app.config["FILE_ASSOC"] = FILE_ASSOCIATION

    app.register_blueprint(main)
    app.register_blueprint(srvRoute)
    return app