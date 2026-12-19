from flask import current_app, redirect, render_template, Blueprint, url_for

main = Blueprint("main", __name__, url_prefix="/")

@main.get("/")
def base():
    return render_template("about.jinja", title="About")

@main.errorhandler(404)
def notFound(err):
    return (render_template("notFound.jinja", errinfo=err), 404)

@main.errorhandler(500)
def serverErr(err):
    return (render_template("srverr.jinja", errinfo=err, errcode=500), 500)