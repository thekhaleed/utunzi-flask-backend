from app.models.blogModel import Blog
from app.models import db
from datetime import datetime, timezone

# Create Blog (admin + writer)
def create_blog(data, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    blog = Blog(
        blog_title=data['blogTitle'],
        blog_subtitle=data['blogSubtitle'],
        blog_category=data['blogCategory'],
        blog_writer=data['blogWriter'],
        blog_content=data['blogContent'],
        blog_image=data['blogImage'],
        date_of_creation=datetime.now(timezone.utc)
    )
    db.session.add(blog)
    db.session.commit()
    return blog, 201

# Read all Blogs
def get_all_blogs():
    return Blog.query.all()

# Read single Blog
def get_blog_by_id(blog_id):
    return Blog.query.get(blog_id)

# Update Blog (admin + writer)
def update_blog(blog_id, data, current_user):
    blog = Blog.query.get(blog_id)
    if not blog:
        return {"error": "Blog not found"}, 404

    if blog.blog_writer != current_user.userID and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    blog.blog_title = data.get('blogTitle', blog.blog_title)
    blog.blog_subtitle = data.get('blogSubtitle', blog.blog_subtitle)
    blog.blog_category = data.get('blogCategory', blog.blog_category)
    blog.blog_content = data.get('blogContent', blog.blog_content)
    blog.blog_image = data.get('blogImage', blog.blog_image)

    db.session.commit()
    return blog, 200

# Delete Blog (admin + writer)
def delete_blog(blog_id, current_user):
    blog = Blog.query.get(blog_id)
    if not blog:
        return {"error": "Blog not found"}, 404

    if blog.blog_writer != current_user.userID and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    db.session.delete(blog)
    db.session.commit()
    return {"message": "Blog deleted"}, 200
