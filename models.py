from sqlalchemy import String,DateTime,Date,ForeignKey,Enum,LargeBinary,Integer
from sqlalchemy.orm import Mapped,mapped_column,relationship,declarative_base
from datetime import datetime,date
from enum import Enum as PyEnum
from typing import List, Optional

class LogType(PyEnum):
    entry = 'entry'
    exit = 'exit'


class BookingStatus(PyEnum):
    upcoming = 'upcoming'
    valid = 'valid'
    expired = 'expired'
    cancelled = 'cancelled'



class TransportMode(PyEnum):
    driving = 'driving'
    on_foot = 'on foot'

class Gender(PyEnum):
    male = 'male'
    female = 'female'
    prefer_not_to_say = 'prefer not to say'

Base = declarative_base()

class Res(Base):
    __tablename__ = "residents"
    res_id: Mapped[int] = mapped_column(Integer,primary_key=True, index=True)
    firstName: Mapped[str] = mapped_column(String(20), nullable=False)
    lastName:Mapped[str] = mapped_column(String(20), nullable=False)
    email:Mapped[str] = mapped_column(String(80),nullable=False,unique=True)
    phoneNumber: Mapped[str] = mapped_column(String(15),nullable=False)
    address: Mapped[str] = mapped_column(String(50),nullable=False)
    passwordHash: Mapped[str] = mapped_column(String(120),nullable=False)
    faceEncoding: Mapped[Optional[bytes]] = mapped_column(LargeBinary,nullable=True)
    gender: Mapped[Gender] = mapped_column(Enum(Gender),nullable=False)

    booking: Mapped[List['Booking']] = relationship(back_populates='resident')

class Visitor(Base):
    __tablename__ = "visitors"
    vis_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    firstName: Mapped[str] = mapped_column(String(20),nullable=False)
    lastName: Mapped[str] = mapped_column(String(20),nullable=False)
    phoneNumber: Mapped[str] = mapped_column(String(15),nullable=False)
    transport: Mapped[TransportMode] = mapped_column(Enum(TransportMode))
    arrivalDate: Mapped[date] = mapped_column(Date,nullable=True)
    nationalIdNumber: Mapped[Optional[str]] = mapped_column(String(20),nullable=True)
    vehicleRegNumber: Mapped[Optional[str]] = mapped_column(String(8),nullable=True, unique=True)

    booking: Mapped[List['Booking']] = relationship(back_populates='visitor')

class Booking(Base):
    __tablename__ = "bookings"
    booking_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    res_id: Mapped[int] = mapped_column(Integer, ForeignKey('residents.res_id'), nullable=False)
    vis_id: Mapped[int] = mapped_column(Integer, ForeignKey('visitors.vis_id'),nullable=False)
    timeCreated: Mapped[datetime] = mapped_column(DateTime,nullable=False,default=datetime.now)
    bookingCode: Mapped[str] = mapped_column(String(6),nullable=False,unique=True)
    bookingStatus: Mapped[BookingStatus] = mapped_column(Enum(BookingStatus),nullable=False,default=BookingStatus.upcoming)

    resident: Mapped['Res'] = relationship(back_populates='booking')
    visitor: Mapped['Visitor'] = relationship(back_populates='booking')
    entry_logs: Mapped['EntryLog'] = relationship(back_populates='booking')

class EntryLog(Base):
    __tablename__ = 'entry/exit logs'
    entryLog_id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    booking_id: Mapped[int] = mapped_column(Integer,ForeignKey('bookings.booking_id'),nullable=False)
    logType: Mapped[LogType] = mapped_column(Enum(LogType),nullable=False)
    timeStamp: Mapped[datetime] = mapped_column(DateTime,nullable=False)

    booking: Mapped['Booking'] = relationship(back_populates='entry_logs')




    