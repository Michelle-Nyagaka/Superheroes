from flask import Flask
from flask_migrate import Migrate
from models import db

# Create Flask app
app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///superheroes.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Link database and migrations
db.init_app(app)
migrate = Migrate(app, db)

# Import routes AFTER app is created
import routes  #ensures all @app.route decorators are registered


# Run server
if __name__ == "__main__":
    app.run(debug=True, port=5555)
