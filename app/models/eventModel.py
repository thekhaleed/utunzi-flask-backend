from datetime import datetime
from . import db

class Event(db.Model):
    eventID = db.Column(db.Integer, primary_key=True)
    eventTitle = db.Column(db.String(255), nullable=False)
    eventCategory = db.Column(db.String(100))
    eventLocation = db.Column(db.String(255))
    eventDate = db.Column(db.DateTime)
    eventImage = db.Column(db.String(255))
    eventURL = db.Column(db.String(255))

    def serialize(self):
        return {
            "eventID": self.eventID,
            "eventTitle": self.eventTitle,
            "eventCategory": self.eventCategory,
            "eventLocation": self.eventLocation,
            "eventDate": self.eventDate.isoformat() if self.eventDate else None,  # Ensure date is in a valid format
            "eventImage": self.eventImage,
            "eventURL": self.eventURL
        }