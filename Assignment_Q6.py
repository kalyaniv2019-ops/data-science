
_patient_counter = 1
_doctor_counter = 1
_appointment_counter = 1
_room_counter = 101

class Patient:
    def __init__(self, name, age, gender):
        global _patient_counter
        self._patient_id = _patient_counter
        _patient_counter += 1
        self._name = name
        self._age = age
        self._gender = gender
        self._medical_history = []

    def get_patient_id(self):
        return self._patient_id

    def get_name(self):
        return self._name

    def get_age(self):
        return self._age

    def get_gender(self):
        return self._gender

    def get_medical_history(self):
        return self._medical_history


    def set_name(self, name):
        self._name = name

    def set_age(self, age):
        self._age = age

    def set_gender(self, gender):
        self._gender = gender

    def add_medical_history(self, record):
        self._medical_history.append(record)

    def __str__(self):
        return f"Patient[ID={self._patient_id}, Name={self._name}, Age={self._age}, Gender={self._gender}]"


class Doctor:
    def __init__(self, name, specialization):
        global _doctor_counter
        self._doctor_id = _doctor_counter
        _doctor_counter += 1
        self._name = name
        self._specialization = specialization
        self._appointments = []

   
    def get_doctor_id(self):
        return self._doctor_id

    def get_name(self):
        return self._name

    def get_specialization(self):
        return self._specialization

    def get_appointments(self):
        return self._appointments

   
    def set_name(self, name):
        self._name = name

    def set_specialization(self, specialization):
        self._specialization = specialization

    def add_appointment(self, appointment):
        self._appointments.append(appointment)

    def __str__(self):
        return f"Doctor[ID={self._doctor_id}, Name={self._name}, Specialization={self._specialization}]"


class Appointment:
    def __init__(self, patient, doctor, date_time):
        global _appointment_counter, _room_counter
        self._appointment_id = _appointment_counter
        _appointment_counter += 1
        self._patient = patient
        self._doctor = doctor
        self._date_time = date_time
        self._room_number = _room_counter
        _room_counter += 1


    def get_appointment_id(self):
        return self._appointment_id

    def get_patient(self):
        return self._patient

    def get_doctor(self):
        return self._doctor

    def get_date_time(self):
        return self._date_time

    def get_room_number(self):
        return self._room_number

    def __str__(self):
        return (f"Appointment[ID={self._appointment_id}, Patient={self._patient.get_name()}, "
                f"Doctor={self._doctor.get_name()}, DateTime={self._date_time}, Room={self._room_number}]")


class Hospital:
    def __init__(self, name):
        self._name = name
        self._patients = []
        self._doctors = []
        self._appointments = []

   
    def add_patient(self, patient):
        self._patients.append(patient)

    def add_doctor(self, doctor):
        self._doctors.append(doctor)


    def schedule_appointment(self, patient_id, doctor_id, date_time):
        patient = self.search_patient_by_id(patient_id)
        doctor = self.search_doctor_by_id(doctor_id)
        if patient and doctor:
            appointment = Appointment(patient, doctor, date_time)
            self._appointments.append(appointment)
            doctor.add_appointment(appointment)
            return appointment
        else:
            print("Patient or Doctor not found.")
            return None


    def view_medical_history(self, patient_id):
        patient = self.search_patient_by_id(patient_id)
        if patient:
            return patient.get_medical_history()
        return None

    def view_doctor_schedule(self, doctor_id):
        doctor = self.search_doctor_by_id(doctor_id)
        if doctor:
            return doctor.get_appointments()
        return None

    def search_patient_by_id(self, patient_id):
        for patient in self._patients:
            if patient.get_patient_id() == patient_id:
                return patient
        return None

    
    def search_doctor_by_id(self, doctor_id):
        for doctor in self._doctors:
            if doctor.get_doctor_id() == doctor_id:
                return doctor
        return None

  
    def generate_report(self):
        return {
            "Total Patients": len(self._patients),
            "Total Doctors": len(self._doctors)
        }

    def __str__(self):
        return f"Hospital[Name={self._name}]"



if __name__ == "__main__":
    hospital = Hospital("City Hospital")

    doc1 = Doctor("Dr. Smith", "Cardiology")
    doc2 = Doctor("Dr. Alice", "Neurology")
    hospital.add_doctor(doc1)
    hospital.add_doctor(doc2)

    
    pat1 = Patient("John Doe", 30, "Male")
    pat2 = Patient("Jane Roe", 25, "Female")
    hospital.add_patient(pat1)
    hospital.add_patient(pat2)


    pat1.add_medical_history("Visited for chest pain")
    pat2.add_medical_history("Routine checkup")

  
    hospital.schedule_appointment(pat1.get_patient_id(), doc1.get_doctor_id(), "2025-10-10 10:00")
    hospital.schedule_appointment(pat2.get_patient_id(), doc2.get_doctor_id(), "2025-10-12 14:00")

    
    print("Medical History of John Doe:")
    print(hospital.view_medical_history(pat1.get_patient_id()))

    
    print("\nAppointments of Dr. Smith:")
    appointments = hospital.view_doctor_schedule(doc1.get_doctor_id())
    for appt in appointments:
        print(appt)


    print("\nHospital Report:")
    print(hospital.generate_report())
