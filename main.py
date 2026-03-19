from add_doctor import add_doctor
from view_doctor import view_doctor
from delete_doctor import delete_doctor
from search_doctor import search_doctor
from add_patient import add_patient
from view_patient import view_patient
from delete_patient import delete_patient
from search_patient import search_patient
from doctor_appointment import doctor_appointment
from doctor_patient_assignment import doctor_patient_assignment

def main_menu():
    while True:
        print("\n=== Hospital Management System ===")
        print("1. ADD DOCTOR")
        print("2. VIEW DOCTORS")
        print("3. DELETE DOCTOR")
        print("4. SEARCH DOCTOR")
        print("5. ADD PATIENT")
        print("6. VIEW PATIENTS")
        print("7. DELETE PATIENT")
        print("8. SEARCH PATIENT")
        print("9. UPDATE DOCTOR APPOINTMENT")
        print("10. DOCTOR-PATIENT ASSIGNMENT")
        print("11. EXIT")
        choice = input("Enter your choice (1-11): ")
        
        if choice == '1': add_doctor()
        elif choice == '2': view_doctor()
        elif choice == '3': delete_doctor()
        elif choice == '4': search_doctor()
        elif choice == '5': add_patient()
        elif choice == '6': view_patient()
        elif choice == '7': delete_patient()
        elif choice == '8': search_patient()
        elif choice == '9': doctor_appointment()
        elif choice == '10': doctor_patient_assignment()
        elif choice == '11':
            print("Thank you for using Hospital Management System!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main_menu()
