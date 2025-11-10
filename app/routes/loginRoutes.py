from flask import Blueprint, request
from flask_cors import cross_origin
from flask_jwt_extended import jwt_required
from app.controllers import loginController
from app.controllers.loginController import login_user, verify_token

login_bp = Blueprint('login_bp', __name__)

# Login Route
@login_bp.route('/login', methods=['POST'])
def login():
    return loginController.login_user()

@login_bp.route('/logout', methods=['POST'])
def logout():
    return loginController.logout()

# Verify Token Route (JWT Protected)
@login_bp.route('/verify-token', methods=['GET'])
@jwt_required()
def verify():
    return loginController.verify_token()
