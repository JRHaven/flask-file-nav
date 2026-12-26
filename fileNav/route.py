from flask import current_app, redirect, render_template, Blueprint, url_for, request, abort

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
    if(not fullPath.exists()):
        abort(404)
    
    dirNames = sorted([p.name for p in fullPath.iterdir() if p.is_dir(follow_symlinks=False)])
    fileNames = sorted([p.name for p in fullPath.iterdir() if p.is_file()])
    
    return render_template(
        "index.jinja",
        thisPath=f"/{str(reqPath)}",
        dirs=dirNames,
        files=fileNames,
        isRoot=str(path) == "",
        title=f"/{reqPath.name}",
        parent=reqPath.parent
    )


@main.errorhandler(404)
def notFound(err):
    return (render_template("notFound.jinja", errinfo=err), 404)

@main.errorhandler(500)
def serverErr(err):
    return (render_template("srverr.jinja", errinfo=err, errcode=500), 500)