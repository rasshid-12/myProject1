from models import Res,Visitor,Booking,EntryLog,LogType,BookingStatus,TransportMode,Gender
from database import get_db
from sqlalchemy.orm import Session
from werkzeug.security import generate_password_hash
from datetime import date,datetime,timedelta
import uuid
from typing import Union,List
from sqlalchemy import and_



def generate_booking_code():
    return str(uuid.uuid4().int)[:4]







def create_resident(db: Session, resident_data: dict):
    try:
        if 'password' not in resident_data:
            raise ValueError("password is required")
        passwordHash = generate_password_hash(resident_data["password"])
        resident_data["passwordHash"] = passwordHash
        del resident_data["password"]

        new_resident = Res(**resident_data)
        db.add(new_resident)
        db.commit()
        db.refresh(new_resident)
        return new_resident
    except Exception as e:
        db.rollback()
        print(f"error creating resident: {str(e)}")
        return None
    

def get_resident(db: Session, res_id: int):
    return db.get(Res, res_id)

def get_residents(db: Session, skip: int=0,limit:int=100):
    return db.query(Res).offset(skip).limit(limit).all()

def update_resident(db: Session, res_id: int, resident_data: dict):
    resident = get_resident(db, res_id)
    if resident:
        for key, value in resident_data.items():
            setattr(resident,key,value)
        db.commit()
        db.refresh(resident)
    return resident
    
def delete_resident(db: Session, res_id: int):
    resident = get_resident(db,res_id)
    if resident:
        db.delete(resident)
        db.commit()
    return resident


def make_booking(
        db: Session,
        res_id: int,
        firstName: str,
        lastName: str,
        phoneNumber: str,
        transport: TransportMode,
        arrivalDate: date)->Booking:
    visitor_data = {
        "firstName": firstName,
        "lastName": lastName,
        "phoneNumber": phoneNumber,
        "transport": transport,
        "arrivalDate": arrivalDate
    }
    db_visitor = Visitor(**visitor_data)
    db.add(db_visitor)
    db.commit()
    db.refresh(db_visitor)

    booking_data = {
        "res_id": res_id,
        "vis_id": db_visitor.vis_id,
        "bookingCode": 'A'+generate_booking_code(),
        "timeCreated": datetime.now(),
        "bookingStatus": BookingStatus.upcoming
    }
    db_booking = Booking(**booking_data)
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    print(f"{db_booking.visitor.firstName} booked successfully, booking code: {db_booking.bookingCode}")


def get_booking(db: Session, booking_id:int)->Union[Booking,None]:
    return db.query(Booking).get(booking_id)



def get_bookings(db: Session, skip:int=0,limit:int=100)->List:
    return db.query(Booking).offset(skip).limit(limit).all()


def updatebKing(db: Session, booking_id:int, booking_data:dict)->Union[Booking,None]:
    booking = get_booking(db, booking_id)
    if booking:
        update_fields = ["firstName","lastName", "phoneNumber", "transport", "arrivalDate"]
        updated = False
        for field in update_fields:
            if field in booking_data and getattr(booking.visitor, field) != booking_data[field]:
                setattr(booking.visitor, field, booking_data[field])
                updated = True
        if updated:
                
                db.commit()
                db.refresh(booking)
        return booking




def update_booking(db:Session, booking_id:int,arrivalDate:date=None,lastName:str=None,firstName: str=None,phoneNumber: str=None, transport:TransportMode=None)->Union[Booking,None]:
    booking = db.query(Booking).get(booking_id)
    if booking:
        if firstName:
            booking.visitor.firstName=firstName
        if lastName:
            booking.visitor.lastName=lastName
        if phoneNumber:
            booking.visitor.phoneNumber=phoneNumber
        if arrivalDate:
             booking.visitor.arrivalDate=arrivalDate
        if transport:
            booking.visitor.transport=transport

        db.commit()
        db.refresh(booking)
    return booking


def delete_booking(db: Session, booking_id: int)-> bool:
    booking = get_booking(db, booking_id)
    if booking:
        db.delete(booking.visitor)
        db.delete(booking)
        db.commit()
        return True
    return False


def update_vis_on_arrival(db: Session, booking_id: int,nationalIdNumber: str,vehicleRegNumber: str=None)->Union[Booking,None]:
    booking = get_booking(db, booking_id)
    if booking:
        try:
            booking.visitor.nationalIdNumber = nationalIdNumber
            if booking.visitor.transport == TransportMode.driving:
                booking.visitor.vehicleRegNumber = vehicleRegNumber
            db.commit()
            db.refresh(booking)
            return booking
        except Exception as e:
            db.rollback()
            raise e
    return None

def expire_booking(session: Session)->Union[Booking,None]:
   print(type(session))
   yesterday = datetime.today() - timedelta(days=1)
   bookings = session.query(Booking).filter(
      and_(
          Booking.visitor.has(Visitor.arrivalDate<=yesterday),
          Booking.bookingStatus != BookingStatus.expired
      )
   ).all()
   for booking in bookings:
       booking.bookingStatus = BookingStatus.expired
       session.commit()
    



    

                        
                    
            
                    


        

        
    


