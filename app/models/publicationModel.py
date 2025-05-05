from datetime import datetime
from . import db


class Publication(db.Model):
    publicationID = db.Column(db.Integer, primary_key=True)
    publicationTitle = db.Column(db.String(255), nullable=False)
    publicationWriter = db.Column(db.String(255))
    publicationCategory = db.Column(db.String(100))
    publicationURL = db.Column(db.String(255))
    publicationAuthorImage = db.Column(db.String(255))
    publicationDate = db.Column(db.DateTime)

    def serialize(self):
        return {
            "publicationID": self.publicationID,
            "publicationTitle": self.publicationTitle,
            "publicationWriter": self.publicationWriter,
            "publicationCategory": self.publicationCategory,
            "publicationURL": self.publicationURL,
            "publicationAuthorImage": self.publicationAuthorImage,
            "publicationDate": self.publicationDate.isoformat() if self.publicationDate else None  # Format date
        }