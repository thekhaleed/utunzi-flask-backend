from datetime import datetime
from . import db

class CageFreeCommitment(db.Model):
    commitmentID = db.Column(db.Integer, primary_key=True)
    commitmentTitle = db.Column(db.String(255), nullable=False)
    commitmentDate = db.Column(db.DateTime)
    commitmentImage = db.Column(db.String(255))

    def serialize(self):
        return {
            "commitmentID": self.commitmentID,
            "commitmentTitle": self.commitmentTitle,
            "commitmentDate": self.commitmentDate.isoformat() if self.commitmentDate else None,  # Ensure date is in a valid format
            "commitmentImage": self.commitmentImage
        }