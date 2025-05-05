from flask import request
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required
from werkzeug.security import check_password_hash
from app.models.userModel import User
from app.models.authModel import Auth
from flask import jsonify, make_response

def login_user():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    if not user:
        return {"error": "Invalid credentials"}, 401

    auth = Auth.query.filter_by(userID=user.userID).first()
    if not auth or not check_password_hash(auth.password, data['password']):
        return {"error": "Invalid credentials"}, 401

    access_token = create_access_token(identity=user.userID)

    response = make_response(jsonify({"user": user.serialize()}))
    response.set_cookie(
        "token",
        access_token,
        httponly=True,
        secure=False,
        samesite="Strict",
        max_age=86400 
    )

    return response

@jwt_required()
def verify_token():
    userID = get_jwt_identity()
    user = User.query.get(userID)
    if user:
        return {"user": user.serialize()}, 200
    return {"error": "Invalid token"}, 401

def logout():
    response = make_response(jsonify({"message": "Logged out"}))
    response.set_cookie("token", "", expires=0, httponly=True, secure=True, samesite="Lax")
    return response
