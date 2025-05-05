from flask import Blueprint
from flask_cors import cross_origin
from app.controllers import userController
from app.middleware.authMiddleware import admin_required, login_required

user_bp = Blueprint('user', __name__)

@user_bp.route('/users', methods=['GET'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
# @login_required
def get_users():
    return userController.get_all_users()

@user_bp.route('/users/<int:user_id>', methods=['GET'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
@login_required
def get_user(user_id):
    return userController.get_user_by_id(user_id)

@user_bp.route('/users', methods=['POST'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
@admin_required
def create_user():
    return userController.create_user()

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
@admin_required
def update_user(user_id):
    return userController.update_user(user_id)

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
@admin_required
def delete_user(user_id):
    return userController.delete_user(user_id)

@user_bp.route('/writers', methods=['GET'])
def get_writers():
    return userController.get_writers()
