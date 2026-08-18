from database import Database
import mysql.connector as mycon
from datetime import datetime
WIDTH = 150

class Patient:

    # Constructor function
    def __init__ (self, db):
        self.db = db

    # ========== ADDING PATIENT ==========
    def add_patient(self, name, DoB, phone, email):
        patient = self.db.execute('insert into Patient (name, DoB, phone, email) values (%s,%s,%s,%s)', (name, DoB, phone, email), commit = True) 
        return patient.lastrowid

    # ========== SEARCH FOR PATIENT ========== 
    def get_patient(self, patientID):
        p = self.db.execute('select * from Patient where patientID = %s', (patientID, )).fetchone()
        #PRINT TABLE
        if p:
            print("\n" + "="*WIDTH)
            print(f"{'ID':<5} | {'NAME':<20} | {'DOB':<12} | {'PHONE':<15} | {'EMAIL':<25}")
            print("-"*WIDTH)
            pid = str(p['patientID'])
            name = p['name']
            dob = str(p['DoB'])
            phone = p['phone']
            email = p['email'] if p['email'] else "N/A"
            print(f"{pid:<5} | {name:<20} | {dob:<12} | {phone:<15} | {email:<25}")
            print("="*WIDTH)
        else:
            print(f"\n [!] Patient with ID {patientID} not found.")    

    # ========== UPDATE PATIENT ==========
    def update_patient(self, patientID=None):
        if patientID is None:
            patientID = int(input("\n Enter Patient ID to select the patient: "))
        p = self.db.execute(
            "SELECT patientID, name, DoB, phone, email FROM Patient WHERE patientID = %s", (patientID,)).fetchone()
        #PRINT TABLE
        if p:
            print("\n" + "="*WIDTH)
            print(f"{'ID':<5} | {'NAME':<20} | {'DOB':<12} | {'PHONE':<15} | {'EMAIL':<25}")
            print("-"*WIDTH)
            pid = str(p['patientID'])
            name = p['name']
            dob = str(p['DoB'])
            phone = p['phone']
            email = p['email'] if p['email'] else "N/A"
            print(f"{pid:<5} | {name:<20} | {dob:<12} | {phone:<15} | {email:<25}")
            print("="*WIDTH)
        else:
            print(f"\n [!] Patient with ID {patientID} not found.")
            input("\n [->] Press ENTER to return to the menu...")
            return
        #MENU TO UPDATE 
        while True:
            print("\n")
            print("="*WIDTH)
            print(f"{ 'EDIT OPTIONS' : ^{WIDTH}}")
            print("="*WIDTH)
            print("\n")
            print(f"{ '[1] NAME  [2] DoB  [3] PHONE  [4] EMAIL  [5] BACK TO MENU ' :^{WIDTH}}")
            choice = input("\n Operation > ").strip()
            #LOGIC FOR CHOICE
            if choice == "1":
                field = "name"
                new_value = input("\n Enter new Name: ").strip()
            elif choice == "2":
                field = "DoB"
                while True:
                    new_value = input("\n Enter new Date of birth (gg/mm/aaaa): ")
                    try:
                        # Convert String in Datatime object
                        new_value = datetime.strptime(new_value, "%d/%m/%Y").date()
                        break
                    except ValueError:
                        print("\n [!] Format not valid, try again.")
            elif choice == "3":
                field = "phone"
                new_value = input("\n Enter new Phone number: ").strip()
            elif choice == "4":
                field = "email"
                new_value = input("\n Enter new Email: ").strip()
            elif choice == "5":
                break
            else:
                input("\n [!] Error \n\n[!] Press ENTER to try again...")
                continue
            #EXECUTE PATIENT UPDATE
            self.db.execute(
                f"UPDATE Patient SET {field} = %s WHERE patientID = %s",
                (new_value, patientID),
                commit=True
            )
            print("\n [+] Information updated.")
            input("\n\n [->] Press ENTER to return to menu...")
            break

    # ========== VIEW ALL PATIENTS ==========
    def view_all_patient(self):
        patients = self.db.execute("SELECT patientID, name, DoB, phone, email FROM Patient").fetchall()
        if not patients:
            print("\n [!] No patients found in the database.")
            return
        #PRINT TABLE USING FRO LOOP TO ITERATE
        print("\n" + "="*WIDTH)
        print(f"{'ID':<5} | {'NAME':<20} | {'DOB':<12} | {'PHONE':<15} | {'EMAIL':<25}")
        print("-"*WIDTH)
        for p in patients:
            pid = p['patientID']
            name = p['name']
            dob = str(p['DoB'])
            phone = p['phone']
            email = p['email'] if p['email'] else "N/A"
            print(f"{pid:<5} | {name:<20} | {dob:<12} | {phone:<15} | {email:<25}")
        print("="*WIDTH)
        input("\n [->] Press ENTER to return to menu...")

    # ========== DELETE PATIENT ==========
    def delete_patient(self, patientID=None):
        if patientID is None:
            patientID = int(input("\n Enter Patient ID to select the patient: "))
        #SHOW PATIENT INFORMATION TROUGH ID
        patient = self.db.execute(
            "SELECT patientID, name, DoB, phone, email FROM Patient WHERE patientID = %s", (patientID,)).fetchone()
        if not patient:
            input(f"\n [->] Press Enter to return to menu...")
            return
        #DOUBLECHECK BEFORE DELETE
        deletion_choice = input(f"\n [->] Delete this Patient?\n\n [1] Yes\n [2] No\n  > ")
        #DELETION CHOICE LOGIC
        if deletion_choice == '1':
            self.db.execute("delete from patient where patientID=%s", (patientID, ), commit = True)
            input("\n [V] Patient successfully deleted.\n\n [->] Press ENTER to return to menu...")
        elif deletion_choice == '2':
            print("\n [X] Patient not deleted.")
            input("\n\n [->] Press Enter to return to menu...")
            



        

