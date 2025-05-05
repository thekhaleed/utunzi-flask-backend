from app.models.commitmentModel import CageFreeCommitment
from app.models import db

# Create Commitment (admin + content manager)
def create_commitment(data, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    commitment = CageFreeCommitment(
        commitment_title=data['commitmentTitle'],
        commitment_date=data['commitmentDate'],
        commitment_image=data['commitmentImage']
    )
    db.session.add(commitment)
    db.session.commit()
    return commitment, 201

# Read all Commitments
def get_all_commitments():
    return CageFreeCommitment.query.all()

# Read single Commitment
def get_commitment_by_id(commitment_id):
    return CageFreeCommitment.query.get(commitment_id)

# Update Commitment (admin + content manager)
def update_commitment(commitment_id, data, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    commitment = CageFreeCommitment.query.get(commitment_id)
    if not commitment:
        return {"error": "Commitment not found"}, 404

    commitment.commitment_title = data.get('commitmentTitle', commitment.commitment_title)
    commitment.commitment_date = data.get('commitmentDate', commitment.commitment_date)
    commitment.commitment_image = data.get('commitmentImage', commitment.commitment_image)

    db.session.commit()
    return commitment, 200

# Delete Commitment (admin + content manager)
def delete_commitment(commitment_id, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    commitment = CageFreeCommitment.query.get(commitment_id)
    if not commitment:
        return {"error": "Commitment not found"}, 404

    db.session.delete(commitment)
    db.session.commit()
    return {"message": "Commitment deleted"}, 200
