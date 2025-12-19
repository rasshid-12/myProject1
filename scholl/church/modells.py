from sqlalchemy import String,DateTime,Date,ForeignKey,Enum,LargeBinary,Integer
from sqlalchemy.orm import Mapped,mapped_column,relationship,declarative_base
from datetime import datetime,date
from enum import Enum as PyEnum
from typing import List, Optional



class Gender(PyEnum):
    male = 'male'
    female = 'female'



class EventStatus(PyEnum):
    upcoming = 'upcoming'
    success = 'success'
    postponed = 'postponed'
    cancelled = 'cancelled'

class GivingType(PyEnum):
    tithe = 'tithe'
    offering = 'offering'
    building = 'building'

class FileType(PyEnum):
    mp3 = "mp3"
    mp4 = "mp4"
    jpg = "jpg"
    png =  "png"
    txt = "txt"
    pdf = "pdf"
    other = "other"







Base = declarative_base()


class Member(Base):
    __tablename__ = "churchMembers"
    member_id: Mapped[int] = mapped_column(Integer,primary_key=True, index=True)
    firstName: Mapped[str] = mapped_column(String(20), nullable=False)
    lastName:Mapped[str] = mapped_column(String(20), nullable=False)
    nationalIdNumber: Mapped[str] = mapped_column(String(15), nullable=False, unique=True)
    dateOfBirth: Mapped[date] = mapped_column(Date, nullable=False)
    baptismalDate: Mapped[date] = mapped_column(Date,nullable=False)
    email:Mapped[str] = mapped_column(String(80),nullable=False,unique=True)
    phoneNumber: Mapped[str] = mapped_column(String(15),nullable=False)
    address: Mapped[str] = mapped_column(String(50),nullable=False)
    passwordHash: Mapped[str] = mapped_column(String(120),nullable=False)
    faceEncoding: Mapped[Optional[bytes]] = mapped_column(LargeBinary,nullable=True)
    gender: Mapped[Gender] = mapped_column(Enum(Gender),nullable=False)

    donation: Mapped[List['Donation']] = relationship(back_populates='member')
    attendance: Mapped[List['Attendance']] = relationship(back_populates='member', passive_deletes=True)
    memberDepartmentLink: Mapped[List['MemberDepartmentLink']] = relationship(back_populates='member')


class Department(Base):
    __tablename__ = "departments"
    department_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    departmentName: Mapped[str] = mapped_column(String(50),nullable=False,unique=True)

    memberDepartmentLink: Mapped[List['MemberDepartmentLink']] = relationship(back_populates='department')
    departmentEventLink: Mapped[List['DepartmentEventLink']] = relationship(back_populates='department')
    


class Sermon(Base):
    __tablename__ = 'sermons' 
    sermon_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    preacher: Mapped[str] = mapped_column(String(20),nullable=False)
    dateDelivered: Mapped[date] = mapped_column(Date,nullable=False)
    videoUrl: Mapped[Optional[bytes]] = mapped_column(LargeBinary,nullable=True)



class Event(Base):
    __tablename__ = "events"
    event_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    eventName: Mapped[str] = mapped_column(String(100),nullable=False)
    eventDate: Mapped[date] = mapped_column(Date,nullable=False)
    venue: Mapped[str] = mapped_column(String(50),nullable=False)
    eventStatus: Mapped[EventStatus] = mapped_column(Enum(EventStatus),nullable=False,default=EventStatus.upcoming)

    attendance: Mapped[List['Attendance']] = relationship(back_populates='event',passive_deletes=True)
    departmentEventLink: Mapped[List['DepartmentEventLink']] = relationship(back_populates='event')

class Donation(Base):
    __tablename__ = "donations/givings"
    giving_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    member_id: Mapped[int] = mapped_column(Integer,ForeignKey('churchMembers.member_id'))
    amount: Mapped[int] = mapped_column(Integer,nullable=False)
    givingType: Mapped[GivingType] = mapped_column(Enum(GivingType), default=GivingType.offering)
    note: Mapped['str'] = mapped_column(String(100), nullable=True)


    member: Mapped['Member'] = relationship(back_populates='donation')


class Attendance(Base):
    __tablename__ = "attendances"
    attendace_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    member_id: Mapped[int] = mapped_column(Integer, ForeignKey('churchMembers.member_id', ondelete='CASCADE'))
    event_id: Mapped[int] = mapped_column(Integer, ForeignKey('events.event_id', ondelete='CASCADE'))


    member: Mapped['Member'] = relationship(back_populates='attendance')
    event: Mapped['Event'] = relationship(back_populates='attendance')

class Media(Base):
    __tablename__ = "medias"
    media_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    fileUrl: Mapped[str] = mapped_column(String(20),nullable=False)
    fileType: Mapped[FileType] = mapped_column(Enum(FileType), default=FileType.mp4)
    uploadDate: Mapped[date] = mapped_column(Date,nullable=False)
    dateModified: Mapped[date] = mapped_column(Date, default=datetime.now())

class MemberDepartmentLink(Base):
    __tablename__ = 'memberDepartmentLinks'
    memberDepartmentLink_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    member_id: Mapped[int] = mapped_column(Integer, ForeignKey('churchMembers.member_id'))
    department_id:Mapped[int] = mapped_column(Integer,ForeignKey('departments.department_id'))

    member: Mapped['Member'] = relationship(back_populates='memberDepartmentLink')
    department: Mapped['Department'] = relationship(back_populates='memberDepartmentLink')

class DepartmentEventLink(Base):
    __tablename__ = "departmentEventLinks"
    departmentEventLink_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    department_id: Mapped[int] = mapped_column(Integer, ForeignKey('departments.department_id'))
    event_id: Mapped[int] = mapped_column(Integer, ForeignKey('events.event_id'))

    department: Mapped['Department'] = relationship(back_populates='departmentEventLink')
    event: Mapped['Event'] = relationship(back_populates='departmentEventLink')




