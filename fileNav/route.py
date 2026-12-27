from flask import current_app, redirect, render_template, Blueprint, url_for, request, abort

import logging, pathlib

main = Blueprint("main", __name__, url_prefix="/")

def isRestrictedBrowser() -> bool:
    return request.user_agent.browser == "edg"

def includeFile(path: pathlib.Path):
    # Previous values and configs
    HIDE_DOTFILES = current_app.config["CONFIGS"].getHideDotfiles()
    USE_SYMLINKS = current_app.config["CONFIGS"].getUseSymlinks()
    name = path.name

    # Disallow checks
    symlinkPass = False
    dotPass = False
    found = False

    # Check symlinks
    # print(f"USE_SYMLINKS: {USE_SYMLINKS}, not: {not USE_SYMLINKS}")
    if(not USE_SYMLINKS):
        if(not path.is_symlink()):
            for parent in path.parents:
                if(parent.is_symlink()):
                    found = True
                    break
            
            symlinkPass = not found
            found = False
        else:
            symlinkPass = False
    else:
        symlinkPass = True

    # Check dotfiles
    if(HIDE_DOTFILES):
        if(not path.name[0] == '.'):
            for parent in path.parents:
                if(len(parent.name) > 0 and parent.name[0] == '.'):
                    found = True
                    break
            
            dotPass = not found
            found = False
        else:
            dotPass = False
    else:
        dotPass = True

    return symlinkPass and dotPass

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