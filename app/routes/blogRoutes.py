from flask import Blueprint, request
from app.controllers import blogsController
from app.middleware.authMiddleware import login_required, admin_required

blog_bp = Blueprint('blog', __name__)

@blog_bp.route('/blogs', methods=['GET'])
def get_blogs():
    return blogsController.get_all_blogs()

@blog_bp.route('/blogs/<int:blog_id>', methods=['GET'])
def get_blog(blog_id):
    return blogsController.get_blog_by_id(blog_id)

@blog_bp.route('/blogs', methods=['POST'])
@admin_required
def create_blog(current_user):
    data = request.get_json()
    return blogsController.create_blog(data, current_user)

@blog_bp.route('/blogs/<int:blog_id>', methods=['PUT'])
@admin_required
def update_blog(blog_id):
    return blogsController.update_blog(blog_id)

@blog_bp.route('/blogs/<int:blog_id>', methods=['DELETE'])
@admin_required
def delete_blog(blog_id, current_user):
    return blogsController.delete_blog(blog_id, current_user)
