import os
basedir = os.path.abspath(os.path.dirname(__file__))

class BaseConfig():
    APP_NAME = os.getenv('APP_NAME') or 'Auth'

    def init_app():
        pass


class DevelopmentConfig(BaseConfig):
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.urandom(12).hex()
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False


config =\
    {
        'development': DevelopmentConfig
    }
