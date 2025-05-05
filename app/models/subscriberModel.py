from datetime import datetime, timezone
from . import db

class EmailSubscriber(db.Model):
    subscriberID = db.Column(db.Integer, primary_key=True)
    subscriberEmail = db.Column(db.String(255), unique=True, nullable=False)
    subscriberDate = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    def serialize(self):
        return {
            "subscriberID": self.subscriberID,
            "subscriberEmail": self.subscriberEmail,
            "subscriberDate": self.subscriberDate.isoformat() if self.subscriberDate else None  # Format date
        }