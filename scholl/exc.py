from create import create_teacher,create_student
from yyy import get_db,SessionLocal
from datetime import datetime,date
from time import time,sleep
from apscheduler.schedulers.blocking import BlockingScheduler

def createTeacher():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        teacher_data = {
        "firstName": 'Trisha',
        "lastName": 'Makoni',
        "nationalIdNumber": '35R37683887V35',
        "email": 'trishamakoni@gmail.com',
        "phoneNumber":'0777723456',
        "address": '453 Eagle Place',
        "passwordHash": 'trisha0987!',
        "gender": 'female'}
        new_teacher = create_teacher(db, teacher_data)
        print(new_teacher)

    except Exception as e:
        print(f"error creating resident: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass





def createStudent():
    db_gen=get_db()
    db = next(db_gen)
    fname = input("enter pupil's first name")
    lname = input("enter pupil's last name")
    classId = int(input("enter pupil's class id"))
    idNum = input("enter pupil's national id number")
    dob = input('enter date of birth in this format (YYYY-MM-DD)')
    dateOfBirth = datetime.strptime(dob, "%Y-%m-%d").date()
    guadiPhonNum = input("enter guardian's contact")
    address = input("enter pupil's residential address")
    
    try:
        student_data = {
            "firstName":fname,
            "lastName": lname,
            "class_id": classId,
            "nationalIdNumber": idNum,
            "dateOfBirth": dateOfBirth,
            "guardianPhoneNumber": guadiPhonNum,
            "address": address,
            "gender": 'male'
        }
        new_student = create_student(db,student_data)
        print(new_student)
    except Exception as e:
        print(f"error while creating student")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

createStudent()