from flask import current_app, redirect, render_template, Blueprint, url_for, request, abort
from .logic import getPathsInPath, includeFile
import logging, pathlib

main = Blueprint("main", __name__, url_prefix="/")

def isRestrictedBrowser() -> bool:
    return request.user_agent.browser == "edg"

@main.route("/", defaults={"path":""})
@main.get("/<path:path>")
def base(path: str):
    if(isRestrictedBrowser()):
        return redirect(url_for("srvRoute.restricted", policy="browser"))
    
    reqPath = pathlib.Path(path)
    fullPath = current_app.config["CONFIGS"].getRoot() / reqPath
    useSymlinks = current_app.config["CONFIGS"].getUseSymlinks()
    if(not fullPath.exists() or not includeFile(fullPath)):
        abort(404)

    dirNames = []
    fileNames = []
    for item in fullPath.iterdir():
        if(item.is_dir(follow_symlinks=True) and includeFile(item)):
            dirNames.append(item.name)
        elif(item.is_file(follow_symlinks=True) and includeFile(item)):
            fileNames.append(item.name)
    
    dirNames = sorted(dirNames)
    fileNames = sorted(fileNames)
    
    return render_template(
        "index.jinja",
        thisPath=f"/{str(reqPath) if str(reqPath) != '.' else ''}",
        dirs=dirNames,
        files=fileNames,
        isRoot=str(path) == "",
        title=f"{reqPath.name.capitalize() if reqPath.name.capitalize() != "" else "Root"}",
        parentDir=reqPath.parent
    )


@main.errorhandler(404)
def notFound(err):
    return (render_template("notFound.jinja", errinfo=err, title=""), 404)

@main.errorhandler(500)
def serverErr(err):
    return (render_template("srverr.jinja", errinfo=err, errcode=500, title=""), 500)