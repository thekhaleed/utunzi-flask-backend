import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "you-should-change-this"
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'utunzi.db')  # or use a MySQL/Postgres URI
    SQLALCHEMY_TRACK_MODIFICATIONS = False