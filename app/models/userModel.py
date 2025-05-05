from datetime import datetime
from . import db

class User(db.Model):
    userID = db.Column(db.Integer, primary_key=True)
    firstName = db.Column(db.String(150), nullable=False)
    lastName = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    isAdmin = db.Column(db.Boolean, default=False)
    isWriter = db.Column(db.Boolean, default=True)
    isContentManager = db.Column(db.Boolean, default=False)

    auth = db.relationship('Auth', backref='user', uselist=False)
    blogs = db.relationship('Blog', backref='writer', lazy=True)

    def serialize(self):
        return {
            "userID": self.userID,
            "firstName": self.firstName,
            "lastName": self.lastName,
            "email": self.email,
            "isAdmin": self.isAdmin,
            "isWriter": self.isWriter,
            "isContentManager": self.isContentManager
        }