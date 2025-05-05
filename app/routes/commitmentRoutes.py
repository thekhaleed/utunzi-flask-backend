from flask import Blueprint
from app.controllers import commitmentsController
from app.middleware.authMiddleware import admin_required

commitment_bp = Blueprint('commitment', __name__)

@commitment_bp.route('/commitments', methods=['GET'])
def get_commitments():
    return commitmentsController.get_all_commitments()

@commitment_bp.route('/commitments', methods=['POST'])
@admin_required
def create_commitment():
    return commitmentsController.create_commitment()

@commitment_bp.route('/commitments/<int:event_id>', methods=['PUT'])
@admin_required
def update_event(commitment_id):
    return commitmentsController.update_event(commitment_id)

@commitment_bp.route('/commitments/<int:commitment_id>', methods=['DELETE'])
@admin_required
def delete_commitment(commitment_id):
    return commitmentsController.delete_commitment(commitment_id)
