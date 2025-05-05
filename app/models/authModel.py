from datetime import datetime
from . import db

class Auth(db.Model):
    authID = db.Column(db.Integer, primary_key=True)
    userID = db.Column(db.Integer, db.ForeignKey('user.userID'), nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def serialize(self):
        return {
            "authID": self.authID,
            "userID": self.userID,
        }