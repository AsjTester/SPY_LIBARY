from flask import *
student_bp = Blueprint('student', __name__)


@student_bp.route('/student-register',methods=['GET','POST'])
def reg_stu():
    return render_template("students/student-register.html")

# @student_bp.route('/student-login')
# def login_stu():
#     return render_template("students/student-login.html")
