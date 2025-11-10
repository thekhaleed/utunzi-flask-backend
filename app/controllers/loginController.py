from datetime import timedelta
from flask import request
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required, set_access_cookies
from werkzeug.security import check_password_hash
from app.models.userModel import User
from app.models.authModel import Auth
from flask import jsonify, make_response
import uuid

def login_user():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    if not user:
        return {"error": "Invalid credentials"}, 402

    auth = Auth.query.filter_by(userID=user.userID).first()
    if not auth or not check_password_hash(auth.password, data['password']):
        return {"error": "Invalid credentials"}, 401

    session_id = str(uuid.uuid4())
   
    access_token = create_access_token(
        identity=str(user.userID),
        additional_claims={"session": session_id},
        fresh=True,
        expires_delta=timedelta(hours=1)
    )

    resp = make_response(jsonify({"msg": "Login successful"}))
    set_access_cookies(resp, access_token)
    return resp

@jwt_required()
def verify_token():
    userID = get_jwt_identity()
    user = User.query.get(userID)
    if user:
        return {"user": user.serialize()}, 200
    return {"error": "Invalid token"}, 401

def logout():
    response = make_response(jsonify({"message": "Logged out"}))
    response.set_cookie("access_token_cookie", "", expires=0, httponly=True, secure=True, samesite="Lax")
    return response
