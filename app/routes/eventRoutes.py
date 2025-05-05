from flask import Blueprint
from app.controllers import eventsController
from app.middleware.authMiddleware import admin_required

event_bp = Blueprint('event', __name__)

@event_bp.route('/events', methods=['GET'])
def get_events():
    return eventsController.get_all_events()

# @event_bp.route('/events/<int:event_id>', methods=['GET'])
# def get_event(event_id):
#     return eventsController.get_event(event_id)

@event_bp.route('/events', methods=['POST'])
@admin_required
def create_event():
    return eventsController.create_event()

@event_bp.route('/events/<int:event_id>', methods=['PUT'])
@admin_required
def update_event(event_id):
    return eventsController.update_event(event_id)

@event_bp.route('/events/<int:event_id>', methods=['DELETE'])
@admin_required
def delete_event(event_id):
    return eventsController.delete_event(event_id)
