from flask import current_app, redirect, render_template, Blueprint, url_for, request

import logging

main = Blueprint("main", __name__, url_prefix="/")

def isRestrictedBrowser() -> bool:
    return request.user_agent.browser == "edg"

@main.get("/")
def base():
    if(isRestrictedBrowser()):
        return redirect(url_for("srvRoute.restricted", policy="browser"))
    
    return redirect(url_for("srvRoute.about"))


@main.errorhandler(404)
def notFound(err):
    return (render_template("notFound.jinja", errinfo=err), 404)

@main.errorhandler(500)
def serverErr(err):
    return (render_template("srverr.jinja", errinfo=err, errcode=500), 500)