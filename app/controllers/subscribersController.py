from app.models.subscriberModel import EmailSubscriber
from app.models import db

def add_subscriber(data):
    subscriber = EmailSubscriber(
        subscriber_email=data['subscriberEmail'],
        subscriber_date=data['subscriberDate']
    )
    db.session.add(subscriber)
    db.session.commit()
    return subscriber, 201

