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
    except ReadException as e:
        logger.error(f"Fatal error while parsing configs:\n{e.msg}")
        exit(e.code)
    
    # Create association dictionary
    FILE_ASSOCIATION = {
        "":"empty.png",
        "7z":"archive.png",
        "a":"binary.png",
        "appimage":"binary.png",
        "bat":"code.png",
        "bmp":"image.png",
        "c":"code.png",
        "class":"binary.png",
        "com":"binary.png",
        "cpp":"code.png",
        "crx":"binary.png",
        "cs":"code.png",
        "css":"css.png",
        "deb":"deb.png",
        "desktop":"empty.png",
        "dll":"binary.png",
        "doc":"rich-text.png",
        "docx":"rich-text.png",
        "exe":"binary.png",
        "gif":"image.png",
        "gpg":"binary.png",
        "gz":"archive.png",
        "h":"code.png",
        "heic":"image.png",
        "htm":"html.png",
        "html":"html.png",
        "ico":"image.png",
        "img":"cd-image.png",
        "iso":"cd-image.png",
        "jar":"java-pkg.png",
        "java":"java.png",
        "jpeg":"image.png",
        "jpg":"image.png",
        "js":"javascript.png",
        "json":"code.png",
        "kdenlive":"code.png",
        "md":"rich-text.png",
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
        "out":"binary.png",
        "part":"binary.png",
        "pdf":"pdf.png",
        "php":"php.png",
        "png":"image.png",
        "ppt":"presentation.png",
        "pptx":"presentation.png",
        "py":"python.png",
        "pyc":"binary.png",
        "rar":"archive.png",
        "rpm":"archive.png",
        "rtf":"rich-text.png",
        "sh":"code.png",
        "svg":"image.png",
        "tar":"archive.png",
        "txt":"text.png",
        "vbox":"code.png",
        "vbs":"code.png",
        "vob":"video.png",
        "wav":"music.png",
        "webm":"music.png",
        "xcf":"binary.png",
        "xls":"spreadsheet.png",
        "xlsx":"spreadsheet.png",
        "xz":"archive.png",
        "zip":"zip.png"
    }
    app.config["FILE_ASSOC"] = FILE_ASSOCIATION
    app.config["CONFIGS"] = config

    app.register_blueprint(main)
    app.register_blueprint(srvRoute)
    return app