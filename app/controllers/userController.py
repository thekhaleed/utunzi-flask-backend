from flask import jsonify
from app.models.userModel import User
from app.models import db

# Create (admin only)
def create_user(data, current_user):
    if not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    new_user = User(
        first_name=data['firstName'],
        last_name=data['lastName'],
        email=data['email'],
        is_admin=data.get('isAdmin', False),
        is_writer=data.get('isWriter', True),
        is_content_manager=data.get('isContentManager', False)
    )
    db.session.add(new_user)
    db.session.commit()
    return new_user, 201

# Read all users
def get_all_users():
    users = User.query.all()
    return jsonify([user.serialize() for user in users])  # Serialize each user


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
    if not current_user.is_admin:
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
