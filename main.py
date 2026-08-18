# Importing Classes User, Patient and Database form respective files
from user import User
from patient import Patient
from database import Database
# getpass to hide the password when typing
from getpass import getpass
# Importing datetime to convert string for Date of Birthday
from datetime import datetime
# Importing os to create a function to clear the screen
import os

# Creating Database Object
db = Database()
# Creating Patient Object connected to Database
user = User(db)
# Creating patient object connected to Database
patient = Patient(db)
# Check if User authorised to login ang manage Patients
current_user = None
# Creating a variable to assign the width of the UI for the System
WIDTH = 150

# Function to clear the screen
def clear_screen():
    # For Windows use 'cls', For Mac/Linux use 'clear'
    os.system('cls' if os.name == 'nt' else 'clear')

# * ========== USER LOGIN/REGISTER MENU ========== *
while True:
    clear_screen()
    print("\n")
    print("="*WIDTH)
    print(f"{' PATIENT MANAGEMENT SYSTEM - LOGIN ':^{WIDTH}}")
    print("="*WIDTH)
    print(f"\n{ '[1] LOGIN    [2] REGISTER    [3] EXIT' : ^{WIDTH}}")
    print("\n" + "-"*WIDTH)

    # ========== USER LOGIN ==========

    # User authentication logic
    auth_choice = input("\n Select an option: ")
    if auth_choice == '1':
        clear_screen()
        print("\n")
        print("="*WIDTH)
        print(f"{' LOGIN ':^{WIDTH}}")
        print("="*WIDTH)
        while True:
            print("\n (Leave empty and press ENTER to go back) ")
            username = input("\n Username: ")
            # Choice to go back if made an error to select the option
            if not username:
                break
            # Using getpass to hide the passwrod while typing
            password = getpass(" Password: ")
            if not password:
                print("\n [!] Password cannot be empty")
            # Calling the function to login the User to the System
            if user.login(username, password):
                # Assing authorisation to User
                current_user = username
                input("\n [V] Login Successful!\n\n [->] Press ENTER to open Dashboard...")
                break
            else:
                input("\n [!] Invalid credentials. Press ENTER to try again...")

    # ========== NEW USER REGISTRATION ==========          
      
    elif auth_choice == '2':
        clear_screen()
        print("\n")
        print("="*WIDTH)
        print(f"{' NEW USER REGISTRATION ' :^{WIDTH}}")
        print("="*WIDTH)
        while True:
            print("\n (Leave empty and press ENTER to go back) ")
            username = input("\n Choose Username: ")
            # Choise to go back if made an error to select the option
            if not username:
                break
            password = getpass(" Choose Password: ")
            if not password:
                print("\n [!] Password cannot be empty")
            # Calling function to register the User to the database  
            if user.register(username, password):
                input("\n [->] Press ENTER to go to Login...")
                break
            else:
                input("\n Press ENTER to try again with a different Username...")

        continue

    # ========== EXIT CHOICE TO SHUTDOWN THE SYSTEM BEFORE LOGIN ==========
    elif auth_choice == '3':
        clear_screen()
        print("\n")
        print("="*WIDTH)
        print(f"{' PATIENT REGISTRATION SYSTEM ':^{WIDTH}}")
        print("="*WIDTH)
        print("\n")
        print(f"{'SHUTTING DOWN...':^{WIDTH}}")
        print("\n")
        print("="*WIDTH)
        print(f"{'GOODBYE!':^{WIDTH}}")
        print("="*WIDTH)
        print("\n" + "-"*WIDTH)
        exit()
        
    # ========== AUTHORISATION CHECK ==========
    if not current_user:
        continue
    
    # * ========== DASHBOARD AFTER USER LOGIN ========== *

    # Menu to manage Patients
    while True:
        clear_screen()   
        print("\n")
        print("="*WIDTH)
        print(f"{'DASHBOARD - Logged in as: ' + current_user.upper() :^{WIDTH}}")
        print("="*WIDTH)
        menu = "[1] ADD  [2] SEARCH  [3] UPDATE  [4] VIEW ALL  [5] DELETE  [6] LOGOUT"
        print(f"\n{ menu : ^{WIDTH}}")
        print("\n" + "-"*WIDTH)
        choice = input('\n Operation > ').strip()   

        # ========== ADD PATIENT ==========
        if choice == '1':
            clear_screen()
            print("\n")
            print("="*WIDTH)
            print(f"{' ADD PATIENT ':^{WIDTH}}")
            print("="*WIDTH)

            while True:
                name = input("\n Name: ").strip()

                if name:
                    break

                print("[!] Name cannot be empty.")

            while True:
                DoB = input("\n Date of birth (gg/mm/yyyy): ").strip()
                try:
                    # Covert string in Datetime Object to avoid error with Databse
                    DoB = datetime.strptime(DoB, "%d/%m/%Y").date()
                    if DoB > datetime.today().date():

                        print("\n [!] Date of birth cannot be in the future.")
                        continue
                    break

                except ValueError:
                    print("\n [!] Format not valid, try again. Use dd/mm/yyyy.")

            while True:
                phone = input("\n Phone number: ").strip()

                if phone and phone.replace("+", " ").repleace(" ", "").isdigit():
                    break
                print("\n [!] Please enter a valid phone number")

            email = input("\n E-mail (Optional): ").strip() or None
            # Creating an object and calling function to add patient
            patient_id = patient.add_patient(name, DoB, phone, email)

            print(f"\n [+] Patient Registered seccessfully! Patient ID assigned: {patient_id}")
            input("\n Press ENTER to return to menu...")

        # ========== SEARCH PATIENT BY ID ==========
        elif choice == '2':
            clear_screen()
            print("\n")
            print("="*WIDTH)
            print(f"{' SEARCH PATIENT ':^{WIDTH}}")
            print("="*WIDTH)
            # Avoiding error if Patient ID is not an integer
            try:
                patientID = int(input("\n Enter Patient ID: "))
                # Calling function to search patient through the Patient ID
                patient.get_patient(patientID)
            except ValueError:
                print("\n [!] Please enter a valid numerical ID")
            input("\n Press ENTER to return to menu...")

        # ========== UPDATE PATIENT ==========
        elif choice == '3':
            clear_screen()
            print("\n")
            print("="*WIDTH)
            print(f"{' UPDATE PATIENT ':^{WIDTH}}")
            print("="*WIDTH)
            # Calling the function to Update Patient
            patient.update_patient() 

        # ========== VIEW ALL PATIENTS ==========
        elif choice == '4':
            clear_screen()
            print("\n")
            print("="*WIDTH)
            print(f"{' VIEW ALL PATIENT ':^{WIDTH}}")
            print("="*WIDTH)
            # Calling function to view all the Patients
            patient.view_all_patient()

        # ========== DELETE PATIENT ==========
        elif choice == '5':
            clear_screen()
            print("\n")
            print("="*WIDTH)
            print(f"{' DELETE PATIENT ':^{WIDTH}}")
            print("="*WIDTH)
            print("\n (Leave empty and press ENTER to bo back)")
            while True:
                patientID_input = input("\n Enter Patient ID to delete: ").strip()
                # Go back if no Patient ID entered
                if patientID_input == "":
                    patientID = None
                    break
                # checking if Patient ID is an Integer
                if not patientID_input.isdigit():
                    print("\n [!] Invalid Patient ID")
                    input("\n [->] Press ENTER to continue...")
                    continue
                patientID = int(patientID_input)
                break
            if patientID is not None:
                # Calling functions to get Patient information and to delete after having a confermation
                patient.get_patient(patientID)
                patient.delete_patient(patientID)

        # ========== SHUTDOWN THE SYSTEM AND LOGGING OUT ==========
        elif choice == "6":
            clear_screen()

            print("\n" + "=" * WIDTH)
            print(f"{'LOGOUT':^{WIDTH}}")
            print("=" * WIDTH)
            print(f"\n{'Logging out user: ' + current_user.upper():^{WIDTH}}")

            current_user = None
            input("\n [->] Press ENTER to return to Login...")
            break
