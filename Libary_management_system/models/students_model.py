from db import db
from flask import *
    
class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    stu_name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    stu_email = db.Column(db.String(100), unique=True, nullable=False)
    stu_phone = db.Column(db.String(10), nullable=False,unique=True)
    # password = db.Column(db.String(100), nullable=False)

    # def __repr__(self):
    #     return f"<Student {self.stu_name}>"