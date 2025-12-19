from sqlalchemy import String,DateTime,Date,ForeignKey,Enum,LargeBinary,Integer
from sqlalchemy.orm import Mapped,mapped_column,relationship,declarative_base
from datetime import datetime,date
from enum import Enum as PyEnum
from typing import List, Optional


class Gender(PyEnum):
    male = 'male'
    female = 'female'
    prefer_not_to_say = 'prefer not to say'






Base = declarative_base()


class Teacher(Base):
    __tablename__ = "teachers"
    teacher_id: Mapped[int] = mapped_column(Integer,primary_key=True, index=True)
    firstName: Mapped[str] = mapped_column(String(20), nullable=False)
    lastName:Mapped[str] = mapped_column(String(20), nullable=False)
    nationalIdNumber: Mapped[str] = mapped_column(String(15), nullable=False, unique=True)
    email:Mapped[str] = mapped_column(String(80),nullable=False,unique=True)
    phoneNumber: Mapped[str] = mapped_column(String(15),nullable=False)
    address: Mapped[str] = mapped_column(String(50),nullable=False)
    passwordHash: Mapped[str] = mapped_column(String(120),nullable=False)
    faceEncoding: Mapped[Optional[bytes]] = mapped_column(LargeBinary,nullable=True)
    gender: Mapped[Gender] = mapped_column(Enum(Gender),nullable=False)

    klass: Mapped[List['Klass']] = relationship(back_populates='teacher')





class Klass(Base):
    __tablename__ = "classes"
    class_id: Mapped[int] = mapped_column(Integer, primary_key=True,index=True)
    className: Mapped[str] = mapped_column(String(7),nullable=False,unique=True)
    classTeacher_id: Mapped[str] = mapped_column(ForeignKey("teachers.teacher_id"),nullable=False)

    teacher: Mapped['Teacher'] = relationship(back_populates="klass")
    student: Mapped[List['Student']] = relationship(back_populates='klass')
    



class Student(Base):
    __tablename__ = "students"
    student_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    firstName: Mapped[str] = mapped_column(String(20), nullable=False)
    lastName:Mapped[str] = mapped_column(String(20), nullable=False)
    class_id: Mapped[int] = mapped_column(ForeignKey("classes.class_id"))
    nationalIdNumber: Mapped[str] = mapped_column(String(15), nullable=False, unique=True)
    dateOfBirth: Mapped[date] = mapped_column(Date, nullable=False)
    guardianPhoneNumber: Mapped[str] = mapped_column(String(15),nullable=False)
    address: Mapped[str] = mapped_column(String(50),nullable=False)
    gender: Mapped[Gender] = mapped_column(Enum(Gender),nullable=False)

    klass: Mapped['Klass'] = relationship(back_populates='student')



