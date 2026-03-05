from flask import *
author_bp = Blueprint('author', __name__)


@author_bp.route('/author-register')
def reg_auth():
    return "register here for author"

# @author_bp.route('/author-login')
# def login_auth():
#     return "login here for author"