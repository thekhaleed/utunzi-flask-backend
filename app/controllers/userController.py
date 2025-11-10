from flask import jsonify
from app.models.userModel import User
from app.models import db

# Create (admin only)
def create_user(data, current_user):
    if not current_user.isAdmin:
        return {"error": "Unauthorized"}, 403

    new_user = User(
        firstName=data['firstName'],
        lastName=data['lastName'],
        email=data['email'],
        isAdmin=data.get('isAdmin', False),
        isWriter=data.get('isWriter', True),
        isContentManager=data.get('isContentManager', False)
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.serialize()), 201

# Read all users
def get_all_users():
    users = User.query.all()
    return jsonify([user.serialize() for user in users]) 


# Read single user
def get_user_by_id(user_id):
    return User.query.get(user_id)

# Update user (admin only)
def update_user(user_id, data, current_user):
    if not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    user = User.query.get(user_id)
    if not user:
        return {"error": "User not found"}, 404

    user.first_name = data.get('firstName', user.first_name)
    user.last_name = data.get('lastName', user.last_name)
    user.email = data.get('email', user.email)
    user.is_admin = data.get('isAdmin', user.is_admin)
    user.is_writer = data.get('isWriter', user.is_writer)
    user.is_content_manager = data.get('isContentManager', user.is_content_manager)

    db.session.commit()
    return user, 200

# Delete user (admin only)
def delete_user(user_id, current_user):
    if not current_user.isAdmin:
        return {"error": "Unauthorized"}, 403

    user = User.query.get(user_id)
    if not user:
        return {"error": "User not found"}, 404

    db.session.delete(user)
    db.session.commit()
    return {"message": "User deleted"}, 200

# Fetch users where is_writer is True
def get_writers():
    writers = User.query.filter_by(is_writer=True).all()  
    return writers

# def bootstrap_user(data):
#     # Only allow if no users exist
#     if User.query.count() > 0:
#         return {"error": "Users already exist"}, 403
    
#     new_user = User(
#         firstName=data["firstName"],
#         lastName=data["lastName"],
#         email=data["email"],
#         isAdmin=True,
#         isWriter=True,
#         isContentManager=False,
#     )
#     db.session.add(new_user)
#     db.session.commit()

#     return {"message": "First user created successfully"}, 200