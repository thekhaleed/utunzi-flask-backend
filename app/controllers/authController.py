from flask import request
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.models.authModel import Auth
from app.models import db
from werkzeug.security import generate_password_hash

from app.models.userModel import User


def admin_create(data, current_user):
    if not current_user or not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    hashed_pw = generate_password_hash(data['password'])
    auth = Auth(user_id=data['userID'], password=hashed_pw)
    db.session.add(auth)
    db.session.commit()
    return {"message": "Auth created successfully"}, 201

# Create Auth (admin only)
def create_auth(data, current_user):
    if not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    hashed_pw = generate_password_hash(data['password'])
    auth = Auth(user_id=data['userID'], password=hashed_pw)
    db.session.add(auth)
    db.session.commit()
    return auth, 201

# Read Auth by user_id
def get_auth_by_user_id(user_id):
    return Auth.query.filter_by(user_id=user_id).first()

# Update Auth (admin only)
def update_auth(user_id, data, current_user):
    if not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    auth = Auth.query.filter_by(user_id=user_id).first()
    if not auth:
        return {"error": "Auth not found"}, 404

    if 'password' in data:
        auth.password = generate_password_hash(data['password'])

    db.session.commit()
    return auth, 200

# Delete Auth (admin only)
def delete_auth(user_id, current_user):
    if not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    auth = Auth.query.filter_by(user_id=user_id).first()
    if not auth:
        return {"error": "Auth not found"}, 404

    db.session.delete(auth)
    db.session.commit()
    return {"message": "Auth deleted"}, 200

def bootstrap_auth(data):
    if Auth.query.count() == 0:
        hashed_pw = generate_password_hash(data['password'])
        auth = Auth(userID=data['userID'], password=hashed_pw)
        db.session.add(auth)
        db.session.commit()
        return {"message": "First auth created (bootstrap mode)"}, 201
