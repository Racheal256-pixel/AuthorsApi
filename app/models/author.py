from app.extensions import db
from datetime import datetime

class Author(db.Model):
    __tablename__ = 'authors'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    contact = db.Column(db.String(50))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    books = db.relationship(
        'Book',
        backref='author',
        lazy=True,
        cascade='all, delete-orphan'
    )

    @property
    def as_json(self):
        return {
            "id": self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "contact": self.contact,
            "books": [
                {
                    "id": book.id,
                    "title": book.title,
                    "isbn": book.isbn
                } for book in self.books
            ]
        }