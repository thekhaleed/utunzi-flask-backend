from flask import Blueprint
from app.controllers import publicationsController
from app.middleware.authMiddleware import admin_required

publication_bp = Blueprint('publication', __name__)

@publication_bp.route('/publications', methods=['GET'])
def get_publications():
    return publicationsController.get_all_publications()

@publication_bp.route('/publications', methods=['POST'])
@admin_required
def create_publication():
    return publicationsController.create_publication()
