from app.models.publicationModel import Publication
from app.models import db

# Create Publication (admin + content manager)
def create_publication(data, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    publication = Publication(
        publication_title=data['publicationTitle'],
        publication_writer=data['publicationWriter'],
        publication_category=data['publicationCategory'],
        publication_url=data['publicationURL'],
        publication_author_image=data['publicationAuthorImage'],
        publication_date=data['publicationDate']
    )
    db.session.add(publication)
    db.session.commit()
    return publication, 201

# Read all Publications
def get_all_publications():
    return Publication.query.all()

# Update Publication (admin + content manager)
def update_publication(publication_id, data, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    publication = Publication.query.get(publication_id)
    if not publication:
        return {"error": "Publication not found"}, 404

    publication.publication_title = data.get('publicationTitle', publication.publication_title)
    publication.publication_writer = data.get('publicationWriter', publication.publication_writer)
    publication.publication_category = data.get('publicationCategory', publication.publication_category)
    publication.publication_url = data.get('publicationURL', publication.publication_url)
    publication.publication_author_image = data.get('publicationAuthorImage', publication.publication_author_image)

    db.session.commit()
    return publication, 200

# Delete Publication (admin + content manager)
def delete_publication(publication_id, current_user):
    if not current_user.is_content_manager and not current_user.is_admin:
        return {"error": "Unauthorized"}, 403

    publication = Publication.query.get(publication_id)
    if not publication:
        return {"error": "Publication not found"}, 404

    db.session.delete(publication)
    db.session.commit()
    return {"message": "Publication deleted"}, 200
