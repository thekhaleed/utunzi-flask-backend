from functools import wraps
from flask import request, jsonify
from app.models.userModel import User
from functools import wraps
import jwt
import os
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from functools import wraps

SECRET_KEY = os.getenv('SECRET_KEY')

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            verify_jwt_in_request()
            user_id = get_jwt_identity() 
            user = User.query.get(user_id)

            if not user:
                return jsonify({'error': 'User not found'}), 404

        except Exception as e:
            import traceback
            print("JWT error:", e)
            traceback.print_exc()
            return jsonify({'error': str(e)}), 401
        

        return f(current_user=user, *args, **kwargs)
    return decorated_function


def admin_required(f):
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        current_user = kwargs.get('current_user')
        if not current_user.isAdmin:
            return jsonify({'error': 'Admin privileges required'}), 403
        return f(*args, **kwargs)
    return decorated_function
