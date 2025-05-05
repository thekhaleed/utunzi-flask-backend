from app.models.eventModel import Event
from app.models import db

# Create Event (admin + content manager)
def create_event(data, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    event = Event(
        event_title=data['eventTitle'],
        event_category=data['eventCategory'],
        event_location=data['eventLocation'],
        event_date=data['eventDate'],
        event_image=data['eventImage'],
        event_url=data['eventURL']
    )
    db.session.add(event)
    db.session.commit()
    return event, 201

# Read all Events
def get_all_events():
    return Event.query.all()

# Read single Event
def get_event_by_id(event_id):
    return Event.query.get(event_id)

# Update Event (admin + content manager)
def update_event(event_id, data, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    event = Event.query.get(event_id)
    if not event:
        return {"error": "Event not found"}, 404

    event.event_title = data.get('eventTitle', event.event_title)
    event.event_category = data.get('eventCategory', event.event_category)
    event.event_location = data.get('eventLocation', event.event_location)
    event.event_date = data.get('eventDate', event.event_date)
    event.event_image = data.get('eventImage', event.event_image)
    event.event_url = data.get('eventURL', event.event_url)

    db.session.commit()
    return event, 200

# Delete Event (admin + content manager)
def delete_event(event_id, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    event = Event.query.get(event_id)
    if not event:
        return {"error": "Event not found"}, 404

    db.session.delete(event)
    db.session.commit()
    return {"message": "Event deleted"}, 200
