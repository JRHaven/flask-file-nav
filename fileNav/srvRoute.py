from flask import current_app, redirect, render_template, Blueprint, url_for

srvRoute = Blueprint("srvRoute", __name__, url_prefix="/server-info")

@srvRoute.get("/")
def base():
    return redirect(url_for("srvRoute.about"))

@srvRoute.get("/about")
def about():
    return render_template("about.jinja", title="About")

@srvRoute.errorhandler(404)
def notFound(err):
    return (render_template("notFound.jinja", errinfo=err), 404)

@srvRoute.errorhandler(500)
def serverErr(err):
    return (render_template("srverr.jinja", errinfo=err, errcode=500), 500)