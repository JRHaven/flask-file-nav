from flask import current_app, redirect, render_template, Blueprint, url_for, request

srvRoute = Blueprint("srvRoute", __name__, url_prefix="/server-info")

@srvRoute.get("/")
def base():
    return redirect(url_for("srvRoute.about"))

@srvRoute.get("/about")
def about():
    return render_template("about.jinja", title="About")

@srvRoute.get("/restricted")
def restricted():
    policy = request.args.get("policy")
    if(policy == "browser"):
        return render_template(
            "restricted.jinja",
            title="Restricted",
            reasonDesc="You are using a restricted browser (likely Edge or IE). We don't like that browser. It should only be used for testing purposes."
        )
    else:
        return render_template(
            "restricted.jinja",
            title="Restricted",
            reasonDesc="This is a generic restriction."
        )

@srvRoute.errorhandler(404)
def notFound(err):
    return (render_template("notFound.jinja", errinfo=err), 404)

@srvRoute.errorhandler(500)
def serverErr(err):
    return (render_template("srverr.jinja", errinfo=err, errcode=500), 500)