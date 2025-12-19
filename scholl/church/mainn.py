from crudd import create_member,get_member,get_members,updaate_member,\
    delete_member,create_department,get_department,get_departments,update_department,\
        delete_department,create_sermon,get_sermon,get_sermons,delete_sermon,create_event,\
            get_event,get_events,delete_event,create_donation,update_donation,updateshit,get_donation,\
                get_donations,delete_donation,create_attendance,get_attendance,get_attendances,delete_attendance,\
                create_media,get_media,get_medias,update_media,delete_media,create_department_event_links,create_member_department_link,\
                get_department_event_link,get_department_event_links,delete_department_event_links
from databbase import get_db
from modells import Member,Donation,GivingType,EventStatus,Event,Media,FileType
from datetime import datetime
from typing import Any,Dict






def createMember():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        firstName = input("member's firstname: ")
        lastName = input("member's lastname: ")
        nationalIdNumber = input("member's nationalIdNumber: ")
        dateOfBirthInput = input("member's date of birth: (YYYY-MM-DD) : ")
        dateOfBirth = datetime.strptime(dateOfBirthInput, "%Y-%m-%d")
        baptismalDateInput = input("member's baptismal date: (YYYY-MM-DD) : ")
        baptismalDate = datetime.strptime(baptismalDateInput, "%Y-%m-%d").date()
        email = input("member's email address: ")
        phoneNumber = input("member's contact: ")
        address = input("member's address: ")
        password = input("create password: ")
        gender = input("member's gender: ")


        member_data:Dict[str,Any] = {
        "firstName": firstName,
        "lastName": lastName,
        "nationalIdNumber": nationalIdNumber,
        "dateOfBirth": dateOfBirth,
        "baptismalDate": baptismalDate,
        "email": email,
        "phoneNumber": phoneNumber,
        "address": address,
        "password": password,
        "gender": gender}
        new_member = create_member(db, member_data)
        print(new_member)

    except Exception as e:
        print(f"error creating resident: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass




def getMember():
    db_gen = get_db()
    db = next(db_gen)
    try:
        member_id = int(input("enter member id"))
        member = get_member(db, member_id)
        if member:
            print("found church member ", member.firstName, member.lastName)
        else:
            print("church member not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def getMembers():
    db_gen = get_db()
    db = next(db_gen)
    try:
        members = get_members(db)
        if members:
            print("all members: ")
            for member in members:
                print(member.firstName, member.lastName, member.address)
        else:
            print("no members found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def update_church_member():
    """
    Guides the user through updating a church member's record.
    This function's logic is now a verified and robust workflow.
    """
    db_gen = get_db()
    db = next(db_gen)

    # Step 1: Request and validate the member ID first.
    try:
        member_id = int(input("Enter the ID of the member to update: "))
    except ValueError:
        print("Invalid input. The member ID must be an integer.")
        db.close()
        return

    # Step 2: Check if the member exists in the database.
    member_data = get_member(db, member_id)
    if member_data is None:
        print("Error: Member with that ID does not exist.")
        db.close()
        return
    else:
        print(f"Member found: {member_data}")

    # Step 3: Prompt the user for fields to update.
    print("\nSelect fields to update (comma-separated):")
    print("1. First Name")
    print("2. Last Name")
    print("3. Phone Number")
    print("4. Email")
    print("5. Address")

    try:
        choices_input = input("Your choices: ")
        # Added a check to ensure choices are valid integers between 1 and 5.
        choices = [int(choice.strip()) for choice in choices_input.split(',') if choice.strip()]
        if not all(1 <= c <= 5 for c in choices):
            raise ValueError
    except (ValueError, IndexError):
        print("Invalid choices. Please enter numbers from 1 to 5 separated by commas.")
        db.close()
        return

    # Step 4: Collect new data based on user choices and build the update_data dictionary.
    update_data: Dict[str,Any] = {}
    if 1 in choices:
        first_name = input("Enter new first name: ")
        if first_name:
            update_data['firstName'] = first_name
    if 2 in choices:
        last_name = input("Enter new last name: ")
        if last_name:
            update_data['lastName'] = last_name
    if 3 in choices:
        phone_number = input("Enter new phone number: ")
        if phone_number:
            update_data['phoneNumber'] = phone_number
    if 4 in choices:
        email = input("Enter new email address: ")
        if email:
            update_data['email'] = email
    if 5 in choices:
        address = input("Enter new address: ")
        if address:
            update_data['address'] = address
            
    if not update_data:
        print("No fields selected for update. No changes were made.")
        db.close()
        return
    updatedMember = updaate_member(db, member_id, update_data)
    if updatedMember:
        print("member succesfully updated")
        db.close()




def deleteMember():
    db_gen = get_db()
    db = next(db_gen)
    try:
        member_id = int(input("enter member id: "))
        confirm = input("are you sure you want to delete member?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_member = delete_member(db,member_id)
            if deleted_member:
                print(f"{deleted_member.firstName}: member deleted")
            else:
                print("member not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def createDepartment():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        departmentName = input("Enter department name: ")


        department_data = {
                "departmentName": departmentName}
        new_department = create_department(db, department_data)
        print(f"{departmentName} department successfully created")
        print(new_department)

    except Exception as e:
        print(f"error creating department: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

def getDepartment():
    db_gen = get_db()
    db = next(db_gen)
    try:
        department_id = int(input("enter department id"))
        department = get_department(db, department_id)
        if department:
            print("found department ", department.departmentName)
        else:
            print("department not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def getDepartments():
    db_gen = get_db()
    db = next(db_gen)
    try:
        departments = get_departments(db)
        if departments:
            print("all departments: ")
            for department in departments:
                print(department.departmentName)
        else:
            print("no departments found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

def updateDepartment():
    db_gen = get_db()
    db = next(db_gen)
    try:
        department_id = int(input("enter department id to update: "))
        updatedDepartmentinput = input("enter new department name: ")
        updated_department_data = {
            "departmentName": updatedDepartmentinput
        }
        updated_department = update_department(db, department_id, updated_department_data)
        if updated_department:
            print(f"department successsfully updated: {updated_department.departmentName}")
        else:
            print("department not found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

def deleteDepartment():
    db_gen = get_db()
    db = next(db_gen)
    try:
        department_id = int(input("enter department id: "))
        confirm = input("are you sure you want to delete department?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_department = delete_department(db,department_id)
            if deleted_department:
                print(f"{deleted_department.departmentName}: department deleted")
            else:
                print("Department not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

        
def createSermon():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        title = input("Enter sermon title: ")
        preacher = input("Enter preacher: ")
        dateDeliverdInput = input("Enter date of delivery:(YYYY-MM-DD) : ")
        dateDeliverd = datetime.strptime(dateDeliverdInput, "%Y-%m-%d")


        sermon_data: Dict[str,Any] = {
            "title": title,
            "preacher": preacher,
            "dateDelivered": dateDeliverd
        }
        new_sermon = create_sermon(db, sermon_data)
        print(f"{title} sermon successfully created")
        print(new_sermon)

    except Exception as e:
        print(f"error creating sermon: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def getSermon():
    db_gen = get_db()
    db = next(db_gen)
    try:
        sermon_id = int(input("sermon id: "))
        sermon = get_sermon(db, sermon_id)
        if sermon:
            print("found sermon: ", sermon.title, ", by : ", sermon.preacher)
        else:
            print("sermon not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def getSermons():
    db_gen = get_db()
    db = next(db_gen)
    try:
        sermons = get_sermons(db)
        if sermons:
            print("all sermons: ")
            for sermon in sermons:
                print(sermon.title)
        else:
            print("no sermons found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def deleteSermon():
    db_gen = get_db()
    db = next(db_gen)
    try:
        sermon_id = int(input("enter sermon id: "))
        confirm = input("are you sure you want to delete this sermon?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_sermon = delete_sermon(db,sermon_id)
            if deleted_sermon:
                print(f"{deleted_sermon.title}: sermon deleted")
            else:
                print("sermon not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def createEvent():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        eventName = input("Name of event: ")
        eventDateInput = input("Enter date of event:(YYYY-MM-DD) : ")
        eventDate = datetime.strptime(eventDateInput, "%Y-%m-%d")
        venue = input("Enter event venue: ")


        event_data:Dict[str,Any] = {
            "eventName": eventName,
            "eventDate": eventDate,
            "venue": venue
        }
        new_event = create_event(db, event_data)
        print(f"{eventName} event successfully created")
        print(new_event)

    except Exception as e:
        print(f"error creating event: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def getEvent():
    db_gen = get_db()
    db = next(db_gen)
    try:
        event_id = int(input("event id: "))
        event = get_event(db, event_id)
        if event:
            print(f"found event {event.eventName}")
        else:
            print("event not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def getEvents():
    db_gen = get_db()
    db = next(db_gen)
    try:
        events = get_events(db)
        if events:
            print("all events: ")
            for event in events:
                print(event.eventName,event.eventStatus)
        else:
            print("no events found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass




def updateEvent():
    db_gen = get_db()
    db = next(db_gen)
    try:
        event_id = int(input("Enter event ID to update: "))
        event = get_event(db,event_id)
        if not event:
            print("Event not found!")
            return

        print("Select fields to update:")
        print("1. event_name")
        print("2. event_date")
        print("3. venue")
        print("4. event_status")
        
        update_data: Dict[str, Any] = {}  # Initialize an empty dictionary to hold the updates
        choices_input = input("Enter choices (comma-separated): ")
        choices = [int(c.strip()) for c in choices_input.split(',')]

        for choice in choices:
            if choice == 1:
                #newName = input("Enter new event name: ")
                update_data["eventName"] = input("Enter new event name: ")
            elif choice == 2:
                newDate = input("enter new date(YYYY-MM-DD): ") 
                update_data["eventDate"] = datetime.strptime(newDate, "%Y-%m-%d").date()
            elif choice == 3:
                newVenue = input("enter new venue: ")
                update_data["venue"] = newVenue
            elif choice == 4:
                print("Choose event status:")
                print("1. upcoming")
                print("2. expired")
                print("3. postponed")
                print("4. cancelled")
                status_choice = input("Choose new event status: ")
                
                if status_choice == '1':
                    update_data["eventStatus"] = EventStatus.upcoming
                elif status_choice == '2':
                    update_data["eventStatus"] = EventStatus.success
                elif status_choice == '3':
                    update_data["eventStatus"] = EventStatus.postponed
                elif status_choice == '4':
                    update_data["eventStatus"] = EventStatus.cancelled
                else:
                    print("Invalid status choice. Skipping.")
                
            else:
                print(f"Invalid choice '{choice}'. Skipping.")

        # Corrected logic: Check if any fields were selected for update
        if update_data:
            updated_event = updateshit(db,event_id, update_data)
            if updated_event:
                print("Event successfully updated!")
            else:
                print("Event not updated.")
        else:
            print("No fields selected for update.")

    except ValueError:
        print("Invalid input.")
    except Exception as e:
        print(f"An error occurred during update: {e}")
    finally:
        db.close()
    


   

    


            



          
        
        



def deleteEvent():
    db_gen = get_db()
    db = next(db_gen)
    try:
        event_id = int(input("enter event id to delete: "))
        confirm = input("are you sure you want to delete this event?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_event = delete_event(db,event_id)
            if deleted_event:
                print(f"{deleted_event.eventName}: event deleted")
            else:
                print("event not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass




def creatDonation():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        member_id = int(input("Member id: "))
        vali=db.get(Member, member_id)
        if vali:
            amount = input("Enter amount : ")
            note = input("Enter note: ")


            donation_data:Dict[str,Any] = {
            "member_id": member_id,
            "amount": amount,
            "note": note}
            new_donation = create_donation(db=db, donation_data=donation_data)
            print(f"{note} event successfully created")
            print(new_donation)
        else:print("member with that id does not exist")

    except Exception as e:
        print(f"error creating donation: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass




def getDonation():
    db_gen = get_db()
    db = next(db_gen)
    try:
        giving_id = int(input("event id: "))
        donation = get_donation(db, giving_id)
        if donation:
            print(f"found donation {donation.givingType}")
        else:
            print("donation not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def getDonations():
    db_gen = get_db()
    db = next(db_gen)
    try:
        donations = get_donations(db)
        if donations:
            print("all donations: ")
            for donation in donations:
                print(donation.givingType,donation.amount,donation.note)
        else:
            print("no donations found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass




def updateDonation():
    db_gen = get_db()
    db = next(db_gen)
    try:
        giving_id = int(input("Enter donation ID to update: "))
        donation = get_donation(db,giving_id)
        if not donation:
            print("donation not found!")
            return

        print("Select fields to update:")
        print("1. amount")
        print("2. giving type")
        print("3. note")
        
        update_data: Dict[str, Any] = {}  # Initialize an empty dictionary to hold the updates
        choices_input = input("Enter choices (comma-separated): ")
        choices = [int(c.strip()) for c in choices_input.split(',')]

        for choice in choices:
            if choice == 1:
                update_data["amount"] = int(input("Enter new amount: "))
            elif choice == 2:
                print("Giving types:")
                print("1. tithe")
                print("2. offering")
                print("3. building fund")
        

                status_choice = input("Choose new giving type: ")
                
                if status_choice == '1':
                    update_data["givingType"] = GivingType.tithe
                elif status_choice == '2':
                    update_data["givingType"] = GivingType.offering
                elif status_choice == '3':
                    update_data["givingType"] = GivingType.building
                else:
                    print("Invalid status choice. Skipping.")
            elif choice == 3:
                update_data["note"] = input("enter new note: ")
            else:
                print(f"Invalid choice '{choice}'. Skipping.")

        # Corrected logic: Check if any fields were selected for update
        if update_data:
            updated_donation = update_donation(db,giving_id, update_data)
            if updated_donation:
                print("Donation successfully updated!")
            else:
                print("Donation not updated.")
        else:
            print("No fields selected for update.")

    except ValueError:
        print("Invalid input.")
    except Exception as e:
        print(f"An error occurred during update: {e}")
    finally:
        db.close()





def deleteDonation():
    db_gen = get_db()
    db = next(db_gen)
    try:
        donation_id = int(input("enter donation id: "))
        confirm = input("are you sure you want to delete this donation?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_donation = delete_donation(db,donation_id)
            if deleted_donation:
                print(f"{deleted_donation.givingType}: donation deleted")
            else:
                print("donation not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass




def createAttendance():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        member_id = int(input("Member id: "))
        event_id = int(input("event id: "))
        vali=db.get(Member, member_id)
        valid =db.get(Event, event_id)
        if vali and valid:
            attendance_data:Dict[str,Any] = {
            "member_id": member_id,
            "event_id": event_id}
            new_attendance = create_attendance(db, attendance_data)
            print(f"attendance successfully created")
            return new_attendance
        else:print("member with that id does not exist or event not found")

    except Exception as e:
        print(f"error creating attendance: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass




def getAttendance():
    db_gen = get_db()
    db = next(db_gen)
    try:
        attendance_id = int(input("attendance id: "))
        attendance = get_attendance(db, attendance_id)
        if attendance:
            print(f"found attendance:{attendance.member.lastName, attendance.member.firstName} attended the {attendance.event.eventName} event")
        else:
            print("attendance not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


def getAttendances():
    db_gen = get_db()
    db = next(db_gen)
    try:
        attendances = get_attendances(db)
        if attendances:
            print("all attendances: ")
            for attendance in attendances:
                print(attendance.member.lastName," attended the ", attendance.event.eventName, " event")
        else:
            print("no attendances found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass





def deleteAttendance():
    db_gen = get_db()
    db = next(db_gen)
    try:
        attendance_id = int(input("enter attendance id to delete: "))
        confirm = input("are you sure you want to delete this attendance?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_attendance = delete_attendance(db,attendance_id)
            if deleted_attendance:
                print(f"attendance deleted")
            else:
                print("attendance not ")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def createMedia():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        title = input("file title: ")
        fileUrl = input("enter file url: ")

        print("select file type:")
        print("1. mp3")
        print("2. mp4")
        print("3. jpg")
        print("4. png")
        print("5. txt")
        print("6. pdf")
        print("7. other")
        media_data:Dict[str,Any]={}

        fileType_input = input("select one number between 1 and 7: ")
        if fileType_input == '1':
            media_data["fileType"] = FileType.mp3
        elif fileType_input == '2':
            media_data["fileType"] = FileType.mp4
        elif fileType_input == '3':
            media_data["fileType"] = FileType.jpg
        elif fileType_input == '4':
             media_data["fileType"] = FileType.png
        elif fileType_input == '5':
            media_data["fileType"] = FileType.txt
        elif fileType_input =='6':
            media_data["fileType"] = FileType.pdf
        elif fileType_input == '7':
            media_data["fileType"] = FileType.other
        else:
            print("invalid choice. Please choose a number between 1 and 7")
        uploadDate = datetime.now()
        media_data:Dict[str,Any] = {
            "title": title,
            "fileUrl":fileUrl,
              "uploadDate": uploadDate }
        new_media = create_media(db, media_data)
        print(f"media successfully created")
        return new_media

    except Exception as e:
        print(f"error creating media: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

def getMedia():
    db_gen = get_db()
    db = next(db_gen)
    try:
        media_id = int(input("media id: "))
        media = get_media(db, media_id)
        if media:
            print(f"found media: {media.title}")
        else:
            print("media not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def getMedias():
    db_gen = get_db()
    db = next(db_gen)
    try:
        medias = get_medias(db)
        if medias:
            print("all medias: ")
            for media in medias:
                print(media.title)
        else:
            print("no medias found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def updateMedia():
    db_gen = get_db()
    db = next(db_gen)
    try:
        media_id = int(input("Enter media ID to update: "))
        media = get_media(db,media_id)
        if not media:
            print("media not found!")
            return

        print("Select fields to update:")
        print("1. title")
        print("2. file url")
        print("3. file type")
        
        update_data: Dict[str, Any] = {}  # Initialize an empty dictionary to hold the updates
        choices_input = input("Enter choices (comma-separated): ")
        choices = [int(c.strip()) for c in choices_input.split(',')]

        for choice in choices:
            if choice == 1:
                update_data["title"] = input("Enter new title: ")
            elif choice == 2:
                update_data["fileUrl"] = input("enter new url: ") 
            elif choice == 3:
                print("Choose file type:")
                print("1. mp3")
                print("2. mp4")
                print("3. jpg")
                print("4. png")
                print("5. txt")
                print("6. pdf")
                print("7. other")
                status_choice = input("Choose new file type: ")
                
                if status_choice == '1':
                    update_data["fileType"] = FileType.mp3
                elif status_choice == '2':
                    update_data["fileType"] = FileType.mp4
                elif status_choice == '3':
                    update_data["fileType"] = FileType.jpg
                elif status_choice == '4':
                    update_data["fileType"] = FileType.png
                elif status_choice == '5':
                    update_data["fileType"] = FileType.txt
                elif status_choice == '6':
                    update_data["fileType"] = FileType.pdf
                elif status_choice == '7':
                    update_data["fileType"] = FileType.other
                else:
                    print("Invalid status choice. Skipping.")
                
            else:
                print(f"Invalid choice '{choice}'. Skipping.")

        # Corrected logic: Check if any fields were selected for update
        if update_data:
            updated_media = update_media(db,media_id, update_data)
            if updated_media:
                print("Media successfully updated!")
            else:
                print("Media not updated.")
        else:
            print("No fields selected for update.")

    except ValueError:
        print("Invalid input.")
    except Exception as e:
        print(f"An error occurred during update: {e}")
    finally:
        db.close()




def deleteMedia():
    db_gen = get_db()
    db = next(db_gen)
    try:
        media_id = int(input("enter media id: "))
        confirm = input("are you sure you want to delete this media?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_media = delete_media(db,media_id)
            if deleted_media:
                print(f"{deleted_media.title}: media deleted")
            else:
                print("media not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass


#Department-event-link logic

def createDepartmentEventLink():
    db_gen=get_db()
    db = next(db_gen)
    
    try:
        department_id = int(input("enter department id: "))
        event_id = int(input("enter event id: "))

        
        link_data:Dict[str,Any]={
            "department_id": department_id,
            "event_id": event_id
        }

        
        
        new_link = create_department_event_links(db, link_data)
        print(f"Department-Event-Link successfully created")
        return new_link

    except Exception as e:
        print(f"error creating department-event-link: {str(e)}")

    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

def getDepartmentEventLink():
    db_gen = get_db()
    db = next(db_gen)
    try:
        departmentEventLink_id = int(input("enter department-event-link id: "))
        link = get_department_event_links(db, departmentEventLink_id)
        if link:
            return link
        else:
            print("Department-event-link not found")
    except Exception as e:
        print(f"error {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass



def getDepartmentEventLinks():
    db_gen = get_db()
    db = next(db_gen)
    try:
        departmentEventLink_id = int(input("enter department-event-link id: "))
        links = get_department_event_link(db,departmentEventLink_id)
        if links:
            print(f"{links.department.departmentName} department is assiciated with {links.event.eventName} event")
        else:
            print("no links between departments and links found found")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass







def deleteDepartmentEventLinks():
    db_gen = get_db()
    db = next(db_gen)
    try:
        departmentEventLink_id = int(input("enter department-event-link id: "))
        confirm = input("are you sure you want to delete this department-event-link?(yes/no): ")
        if confirm.lower()=="yes":
            deleted_departmentEventLink = delete_department_event_links(db,departmentEventLink_id)
            if deleted_departmentEventLink:
                print(f"{deleted_departmentEventLink.departmentEventLink_id} : department-event-link deleted")
            else:
                print("department-event-link not found")
        else:
            print("deletion cancelled")
    except Exception as e:
        print(f"error: {str(e)}")
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass









#deleteMedia()
#createEvent()
#getAttendances()
#updateMedia()
#getMedias()
#updateDonation()



    















#createMember()
#2. getMember()
#3. getMembers()
#4. update_church_member()
#5. deleteMember()
#6. createDepartment()
#7. getDepartment()
#8. getDepartments()
#9. updateDepartment()
#10. deleteDepartment()
#11. createSermon()
#12. getSermon()
#13. getSermons()
#14. deleteSermon()
#15. createEvent()
#16. getEvent()
#17. getEvents()
#18. updateEvent()
#19. deleteEvent()
#20. createDonation()
#21. getDonation()
#22. getDonations()
#21. updateDonation()
#createDepartmentEventLink()
