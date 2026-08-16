import os
basedir = os.path.abspath(os.path.dirname(__file__))

class BaseConfig():
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.urandom(12).hex()
    APP_NAME = os.getenv('APP_NAME') or 'Auth'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    def init_app():
        pass


class DevelopmentConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL')

class TestConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = os.environ.get('TEST_DATABASE_URL')



config =\
    {
        'development': DevelopmentConfig,
        'testing': TestConfig
    }
