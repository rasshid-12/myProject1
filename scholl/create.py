from set import Teacher,Klass,Student
from yyy import get_db
from sqlalchemy.orm import Session
from werkzeug.security import generate_password_hash
from datetime import date,datetime,timedelta
import uuid
from typing import Union,List
from sqlalchemy import and_



def create_teacher(db: Session, teacher_data: dict):
    try:

        new_teacher = Teacher(**teacher_data)
        db.add(new_teacher)
        db.commit()
        db.refresh(new_teacher)
        return new_teacher
    except Exception as e:
        db.rollback()
        print(f"error creating teacher: {str(e)}")
        return None
    

def create_student(db: Session, student_data: dict):
    try:
        new_student = Student(**student_data)
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student
    except Exception as e:
        db.rollback()
        print(f"error creating student")
        return None