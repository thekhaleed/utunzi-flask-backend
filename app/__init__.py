from flask import Flask
from flask_cors import CORS
from app.models import db
from dotenv import load_dotenv
import os
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager

# Load environment variables
load_dotenv()

# Import Blueprints
from app.routes.authRoutes import auth_bp
from app.routes.blogRoutes import blog_bp
from app.routes.commitmentRoutes import commitment_bp
from app.routes.eventRoutes import event_bp
from app.routes.loginRoutes import login_bp
from app.routes.publicationRoutes import publication_bp
from app.routes.subscriberRoutes import subscriber_bp
from app.routes.userRoutes import user_bp
from app.routes.loginRoutes import login_bp

jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config["JWT_SECRET_KEY"] = os.getenv('JWT_SECRET_KEY')

    jwt.init_app(app)

    db.init_app(app)
    CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)
    # CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}}, supports_credentials=True)
    # CORS(app, origins="http://localhost:3000", supports_credentials=True)
    migrate = Migrate(app, db)

    # Register Blueprints
    app.register_blueprint(user_bp, url_prefix="/api/users")
    app.register_blueprint(blog_bp, url_prefix="/api/blogs")
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(event_bp, url_prefix="/api/events")
    app.register_blueprint(commitment_bp, url_prefix="/api/commitments")
    app.register_blueprint(publication_bp, url_prefix="/api/publications")
    app.register_blueprint(subscriber_bp, url_prefix="/api/subscribers")
    app.register_blueprint(login_bp, url_prefix="/api/auth")

    return app

# Only if not using factory pattern
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
