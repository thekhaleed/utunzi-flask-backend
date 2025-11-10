from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.controllers.authController import (
    create_auth,
    get_auth_by_user_id,
    update_auth,
    delete_auth,
    # bootstrap_auth
)
from  app.models.userModel import User

auth_bp = Blueprint("auth_bp", __name__, url_prefix="/api/auth")

# Helper to get current user from token
def get_current_user():
    user_id = get_jwt_identity()
    return User.query.get(user_id)

# Create Auth (admin only)
@auth_bp.route("", methods=["POST"])
@jwt_required()
def create_auth():
    data = request.get_json()
    current_user = get_current_user()
    return create_auth(data, current_user)

# Get Auth by user_id (admin only)
@auth_bp.route("/<int:user_id>", methods=["GET"])
@jwt_required()
def get_auth_by_user_id_route(user_id):
    current_user = get_current_user()
    if not current_user.is_admin:
        return {"error": "Unauthorized"}, 403
    return get_auth_by_user_id(user_id)

# Update Auth (admin only)
@auth_bp.route("/<int:user_id>", methods=["PUT"])
@jwt_required()
def update_auth_route(user_id):
    data = request.get_json()
    current_user = get_current_user()
    return update_auth(user_id, data, current_user)

# Delete Auth (admin only)
@auth_bp.route("/<int:user_id>", methods=["DELETE"])
@jwt_required()
def delete_auth_route(user_id):
    current_user = get_current_user()
    return delete_auth(user_id, current_user)

# @auth_bp.route("/register", methods=["POST"])
# def register():
#     data = request.get_json()
#     print(data)
#     return bootstrap_auth(data)

    