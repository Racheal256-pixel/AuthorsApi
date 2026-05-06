# Importing SQLAlchemy database instance from app extensions
# Used to define models, tables, columns, and relationships
from app.extensions import db

# Importing datetime to handle timestamps (created_at, updated_at)
from datetime import datetime


# User model represents the 'users' table in the database
class User(db.Model):

    # Explicit table name in the database
    __tablename__ = "users"


    # Primary key: uniquely identifies each user
    id = db.Column(db.Integer, primary_key=True)

    # User's first name (required)
    first_name = db.Column(db.String(50), nullable=False)

    # User's last name (required)
    last_name = db.Column(db.String(100), nullable=False)

    # Email address of the user (required)
    email = db.Column(db.String(100), nullable=False)

    # Profile image (optional)
    image = db.Column(db.String(255), nullable=True)

    # Contact number (must be unique and required)
    contact = db.Column(db.String(50), nullable=False, unique=True)

    # Password (stored as hashed text ideally)
    password = db.Column(db.Text(), nullable=False)

    # Short biography or description (optional)
    biography = db.Column(db.Text(), nullable=True)

    # Type of user (default is 'author')
    user_type = db.Column(db.String(20), default='author')

    # Timestamp when user is created
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Timestamp when user is updated
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)


    # Used to initialize a User object when creating a new record
def __init__(
        self,
        first_name,
        last_name,
        email,
        contact,
        password,
        biography=None,
        user_type='author',
        image=None
    ):
        # Assign values to object properties
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.contact = contact
        self.password = password
        self.biography = biography
        self.user_type = user_type
        self.image = image

    # Returns full name of user (last name + first name)
    def get_full_name(self):
        return f"{self.last_name} {self.first_name}"