from datetime import datetime
from . import db

class Blog(db.Model):
    blogID = db.Column(db.Integer, primary_key=True)
    blogTitle = db.Column(db.String(255), nullable=False)
    blogSubtitle = db.Column(db.String(255))
    blogCategory = db.Column(db.String(100), nullable=False)
    blogWriter = db.Column(db.Integer, db.ForeignKey('user.userID'), nullable=False)
    dateOfCreation = db.Column(db.DateTime, default=datetime.utcnow)
    blogImage = db.Column(db.String(255))
    blogContent = db.Column(db.Text)

    def serialize(self):
        return {
            "blogID": self.blogID,
            "blogTitle": self.blogTitle,
            "blogSubtitle": self.blogSubtitle,
            "blogCategory": self.blogCategory,
            "blogWriter": self.blogWriter,
            "writerName": f"{self.writer.firstName} {self.writer.lastName}",  # Serialize writer's name
            "dateOfCreation": self.dateOfCreation.isoformat(),
            "blogImage": self.blogImage,
            "blogContent": self.blogContent
        }