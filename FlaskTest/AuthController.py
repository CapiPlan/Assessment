from flask import Flask, render_template, request, redirect, url_for, Blueprint

auth = Blueprint("auth", __name__)


@auth.route("/")
def home():
    return redirect(url_for("auth.login"))


@auth.route("/login", methods=["GET", "POST"])
def login():
    # Add Functionality to login
    return render_template("auth/login.html")


