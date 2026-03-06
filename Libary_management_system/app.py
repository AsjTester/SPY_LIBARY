from flask import *
from db import *
from config import Config
from models import *
from flask_migrate import Migrate
from routes.students_routes import student_bp 
from routes.authors_routes import author_bp
from sqlalchemy import text

app=Flask(__name__)

# load configuration from config.py
app.config.from_object(Config)

# initialize the database with the app
db.init_app(app)
migrate = Migrate(app, db)

# route to check database health return json response with status
@app.route("/db-health")
def db_health():
    try:
        db.session.execute(text("SELECT 1"))  # Simple query to check database connection
        return {"status": "healthy","database": "connected"}
    except Exception as e:
        return {"status": str(e)}


# home route to render the home page
@app.route("/")
def home():
    return render_template("home.html")

# register blueprints for students and authors
app.register_blueprint(student_bp,url_prefix='/student')
app.register_blueprint(author_bp,url_prefix='/author')

# run the app
if __name__ == "__main__":
    app.run(debug=True)