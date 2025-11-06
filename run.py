from app.app import create_app
from app.models import db

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # This will create the database and tables
    # We'll run on port 5000, which matches the proxy in your package.json
    app.run(debug=True, port=5000)