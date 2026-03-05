from flask import *
from routes.students_routes import student_bp 
from routes.authors_routes import author_bp
app=Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


app.register_blueprint(student_bp,url_prefix='/student')
app.register_blueprint(author_bp,url_prefix='/author')

app.run(debug=True)