from flask import render_template
from flask_login import login_required
from . import main

@main.route('/')
def index():
    return render_template("/index.html")

@main.route('/protected')
@login_required
def protected():
    return "You must be logged in, if you have access to this page!"
