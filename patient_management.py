import json
import os

class Patient:
    def __init__(self,patient_id, name, age, blood_group):
        self.patient_id=patient_id
        self.name=name
        self.age=age
        self.blood_group=blood_group
        self.medical_history=[]  #patient details

    def add_diagnosis(self, diagnosis, prescription):
        self.medical_history.append({'Diagnosis': diagnosis, 'Prescription': prescription})
        print(f"Record added for {self.name}.")     #add medical history
        
    def view_profile(self):
        print("\n" + "=" * 35)
        print(f"ID: {self.patient_id} | Name: {self.name}")
        print(f"Age:{self.age} | Blood Group: {self.blood_group}")
        print('-' *35)          #to view profile

        if not self.medical_history:
            print("No medical history on file.")
        else:
            for index, visit in enumerate(self.medical_history, start=1):
                print(f"Visit {index}: {visit['Diagnosis']} -> Rx: {visit['Prescription']}")
        print("=" * 35 + "\n")     #to view medical history with whole profile details

    def to_dict(self):          #Converts the Patient object into a dictionary so JSON can save it.
        return {
        "patient_id": self.patient_id,
        "name": self.name,
        "age": self.age,
        "blood_group": self.blood_group,
        "medical_history": self.medical_history
        }



class ClinicSystem:
    def __init__(self,filename="patients.json"):
        self.filename = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                filename
            )
        self.patients = {}         #patients list created
        self.load_data()  # Automatically loads existing records on startup
    

    def save_data(self):        #Converts all Patient objects to dictionaries and writes them to patients.json.
        data_to_save = {}
        for p_id, patient_obj in self.patients.items():
            data_to_save[p_id] = patient_obj.to_dict()

        with open(self.filename, "w") as file:
            json.dump(data_to_save, file, indent=4)

    def load_data(self):        #Reads patients.json (if it exists) and rebuilds the Patient objects."""
        if not os.path.exists(self.filename):
            return  # First time running the app—no file exists yet

        with open(self.filename, "r") as file:
            loaded_data = json.load(file)
            for p_id, details in loaded_data.items():
                patient = Patient(
                    details["patient_id"],
                    details["name"],
                    details["age"],
                    details["blood_group"]
                )
                patient.medical_history = details["medical_history"]
                self.patients[p_id] = patient

    def register_patient(self):
        p_id = input("Enter Patient Id(e.g., P001): ").strip()
        if p_id in self.patients:
            print("A patient with that ID already exists")
            return      #only if patient id exists already
        name = input("Full Name: ").strip()
        age = input("Age: ").strip()
        blood_group = input("Blood Group: ").strip()

        new_patient = Patient(p_id, name, age, blood_group)     #this added new patient to previous Patient class
        self.patients[p_id]=new_patient         #this makes the p_id key to the new_patient value
        self.save_data()  # Save immediately after registering!
        print(f"{name} registered successfully!")

    def find_patient(self):
        find_id = input("What patient ID are you looking for?: ").strip()
        if find_id in self.patients:
            patient = self.patients[find_id]  # Returns the whole Patient object!
            return patient
        else:
            return None

    def view_all_patients(self):
        if not self.patients:
            print("No patient records found.")
            return

        print("\n--- ALL PATIENT RECORDS ---")

        for patient in self.patients.values():
            patient.view_profile()
        


clinic = ClinicSystem()

while True:
    print("\n--- CLINIC RECORD SYSTEM ---")
    print("1. Register New Patient")
    print("2. Add Diagnosis / Prescription")
    print("3. View Patient Record")
    print("4. View All Patient Records")
    print("5. Exit")

    choice = input("Choose an option (1-5): ").strip()

    if choice == "1":
        clinic.register_patient()

    elif choice == "2":
        patient = clinic.find_patient()
        if patient:
            diagnosis = input("Enter Diagnosis: ")
            prescription = input("Enter Prescription: ")
            patient.add_diagnosis(diagnosis, prescription)
            clinic.save_data()  # Save immediately after adding a diagnosis!
        else:
            print("Patient not found.")

    elif choice == "3":
        patient = clinic.find_patient()
        if patient:
            patient.view_profile()
        else:
            print("Patient not found.")

    elif choice == "4":
        clinic.view_all_patients()

    elif choice == "5":
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
