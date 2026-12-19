from flask import current_app, redirect, render_template, Blueprint, url_for

main = Blueprint("main", __name__, url_prefix="/")

@main.get("/")
def base():
    return "It Works"