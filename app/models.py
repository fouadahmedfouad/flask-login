from . import db, login_manager

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

