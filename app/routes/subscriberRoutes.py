from flask import Blueprint
from app.controllers import subscribersController

subscriber_bp = Blueprint('subscriber', __name__)

@subscriber_bp.route('/subscribers', methods=['POST'])
def subscribe():
    return subscribersController.add_subscriber()

# @subscriber_bp.route('/subscribers', methods=['GET'])
# def get_all_subscribers():
#     return subscribersController.get_all_subscribers()
