from flask import Blueprint, request
from flask_cors import cross_origin
from flask_jwt_extended import get_current_user
from app.controllers import userController
from app.middleware.authMiddleware import admin_required, login_required

user_bp = Blueprint('user', __name__)

@user_bp.route('/users', methods=['GET'])
@admin_required
def get_users(current_user):
    return userController.get_all_users()

@user_bp.route('/users/<int:user_id>', methods=['GET'])
@login_required
def get_user(user_id):
    return userController.get_user_by_id(user_id)

@user_bp.route('/users', methods=['POST'])
@admin_required
def create_user(current_user):
    data = request.get_json()
    return userController.create_user(data, current_user)

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
@admin_required
def update_user(user_id):
    return userController.update_user(user_id)

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
@admin_required
def delete_user(user_id, current_user):
    return userController.delete_user(user_id, current_user)

@user_bp.route('/writers', methods=['GET'])
def get_writers():
    return userController.get_writers()

"""
Used for first time creation of auth
"""
# @user_bp.route("/register", methods=["POST"])
# def register():
#     data = request.get_json()
#     return userController.bootstrap_user(data)