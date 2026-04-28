# run.py
from app import create_app, db

app = create_app()

# Create tables automatically when the app starts
with app.app_context():
    db.create_all()
    
# Update the debug mode to true
if __name__ == "__main__":
    app.run(debug=True)