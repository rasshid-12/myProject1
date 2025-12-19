from crud import create_resident,get_resident,get_residents,update_resident,delete_resident,make_booking,update_booking,get_booking,get_bookings,updatebKing,delete_booking,update_vis_on_arrival,expire_booking
from database import get_db,SessionLocal
from models import TransportMode,Res,Visitor,Booking,EntryLog
from datetime import datetime,date
from time import time,sleep
from apscheduler.schedulers.blocking import BlockingScheduler



def createRes():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        resident_data = {
        "firstName": 'Trisha',
        "lastName": 'Makoni',
        "email": 'trishamakoni@gmail.com',
        "phoneNumber":'0777723456',
        "address": '453 Eagle Place',
        "password": 'trisha0987!',
        "gender": 'female'}
        new_resident = create_resident(db, resident_data)
        print(new_resident)

    except Exception as e:
        print(f"error creating resident: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def getResident():
    db_gen = get_db()
    db = next(db_gen)
    try:
        res_id = int(input("enter resident id"))
        resident = get_resident(db, res_id)
        if resident:
            print("found resident ", resident.firstName, resident.lastName)
        else:
            print("resident not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def getResidents():
    db_gen = get_db()
    db = next(db_gen)
    try:
        residents = get_residents(db)
        if residents:
            print("all resident: ")
            for resident in residents:
                print(resident.firstName, resident.lastName, resident.address)
        else:
            print("no residents found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def updateResident():
    db_gen = get_db()
    db = next(db_gen)
    try:
        res_id = int(input("enter resident id to update: "))
        updated_resident_data = {
            "firstName": "Rashawn",
            "email": "rashaw@gmail.com"
        }
        updated_resident = update_resident(db, res_id, updated_resident_data)
        if updated_resident:
            print(f"resident successsfully updated: {updated_resident.firstName} {updated_resident.lastName}")
        else:
            print("residont not found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def deleteRes():
    db_gen = get_db()
    db = next(db_gen)
    try:
        res_id = int(input("enter resident id: "))
        confirm = input("are you sure you want to delete resident?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_resident = delete_resident(db,res_id)
            if deleted_resident:
                print(f"{deleted_resident.firstName}: resident deleted")
            else:
                print("resident not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass
        
def makeBooking():
    res_id = int(input("enter resident id: "))
    firstName = input("visitor first name: ")
    lastName = input("visitor last name: ")
    phoneNumber = input("visitor phone number")
    
    print("select transport mode")
    print("1. On foot")
    print("2. Driving")

    tansportChoice = input("enter your choice (1/2): ")
    if tansportChoice =="1":
        transport = TransportMode.on_foot
    elif tansportChoice == "2":
        transport = TransportMode.driving
    else:
        print("invalid choice.Defaulting to 'On foot'")
        transport = TransportMode.on_foot
    
    while True:
        try:
             arrivalDateInput = input("enter arrival date: (YYYY-MM-DD): ")
             arrivalDate = datetime.strptime(arrivalDateInput, "%Y-%m-%d").date()
             if arrivalDate >= date.today():
                 break
             else:
                 print("arrival date must be today or in the future")
        except ValueError:
            print("invalid date format")




    db = next(get_db())
    try:
        booking = make_booking(db, res_id,firstName,lastName,phoneNumber,transport,arrivalDate)
        
    finally:
        db.close()


def getBooking():
    db_gen = get_db()
    db = next(db_gen)
    booking_id = int(input("enter booking id: "))
    booking = get_booking(db,booking_id)
    if booking:
        print(f"booking {booking.booking_id} found")
    else:
        print(f"booking {booking_id} not found")


def getBookings():
    db_gen = get_db()
    db = next(db_gen)
    bookings = get_bookings(db)
    for booking in bookings:
        print(f"{booking.visitor.firstName} {booking.visitor.lastName} visiting {booking.resident.firstName} {booking.resident.lastName} address: {booking.resident.address} booking code: {booking.bookingCode}")




def updateShit():
    db_gen = get_db()
    db = next(db_gen)

    booking_id = int(input("booking id: "))

    booking_data = {
        "lastName": "Chisora",
        "transport": "driving"
    }
    updated_booking = updatebKing(db,booking_id,booking_data)
    if updated_booking:
        print("booking updated successfully")
        print(booking_data)
    else:
        print(f"booking {booking_id} not found")





def updateBooking():
    db_gen = get_db()
    db = next(db_gen)
    booking_id = int(input("booking id: "))

    print("select fields to update:")
    print("1. first name")
    print("2. last name")
    print("3. phone number")
    print("4. transport type")
    print("5. arrival date")

    while True:
        try:
            choices = input("enter choices(comma-separated): ")
            choices = [int(choice) for choice in choices.split(",")]
            if all(1 <= choice <= 5 for choice in choices):
                break
            else:
                print("invalid choice. please choose between 1 and 5")
        except ValueError:
            print("invalid input.Please enter numbers seperated by commas.")

    update_params = {}

    for choice in choices:
        if choice == 1:
            update_params["firstName"] = input("enter new first name: ")
        elif choice == 2:
            update_params["lastName"] = input("enter new last name: ")
        elif choice == 3:
            update_params["phoneNumber"] = input("enter new phone number: ")
        elif choice == 4:
            print("select transport type")
            print("1. driving")
            print("2. on foot")
            transport_choice = input("enter new transport choice(1/2): ")
            if transport_choice == "1":
                update_params["transport"] = TransportMode.driving
            elif transport_choice == "2":
                update_params["transport"] = TransportMode.on_foot
            else:
                print("invalid input")
        elif choice == 5:
            while True:
                try:
                    arrival_date_input = input("enter new arrival date(YYYY-MM-DD): ")
                    update_params["arrivalDate"] = datetime.strptime(arrival_date_input, "%Y-%m-%d").date()
                    break
                except ValueError:
                    print("invalid date format. Please use YYYY-MM-DD")
        try:
            updated_booking = update_booking(db,booking_id,**update_params)
            if updated_booking:
                print("booking successfully updated")
            else:
                print("booking not found")

        except Exception as e:
            print(f"an error occurd: {str(e)}")
        finally:
            db.close()



def deleteBooking():
    db_gen = get_db()
    db = next(db_gen)
    try:
        booking_id = int(input(" booking id: "))
        confirm = input("are you sure you want to delete(yes/no): ")
        if confirm.lower()=="yes":
            deleted_booking = delete_booking(db, booking_id)
            if deleted_booking:
                print(f"booking with ID {booking_id} successfully deleted")
            else:
                print(f"{booking_id} not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def updateVisOnArrival():
    db_gen = get_db()
    db = next(db_gen)

    try:
        booking_id = int(input("booking id: "))
        nationalIdNumber = input("enter national id number: ")
        vehicleRegNumber = input("vehicle reg number: ")

        booking = update_vis_on_arrival(db,booking_id,nationalIdNumber,vehicleRegNumber)
        if booking:
            print("successfully served")
        else:
            print("booking not found")
    except Exception as e:
        print(f"an error occured: {str(e)} ")
    finally:
        db.close()


def job():
    sesson = SessionLocal()
    try:
        expire_booking(sesson)
        print(f"expired bookings at {datetime.now()}")
    except Exception as e:
        print(f"an error occurred: {e}")
    finally:
        sesson.close()
    

def expireVis():
   scheduler = BlockingScheduler()
   scheduler.add_job(job,'interval',minutes=1)
   scheduler.start()

    






 







    





#createRes()
#getResident()
#getResidents()
#updateResident()
#deleteRes()
#makeBooking()
#getBooking()
#getBookings()
#updateShit()
#deleteBooking()
#updateVisOnArrival()
#expireVis()