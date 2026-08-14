from . import main
from flask_login import login_required

@main.route('/')
def index():
    return "Hello, World!"

@main.route('/protected')
@login_required
def protected():
    return "You must be logged in, if you have access to this page!"
