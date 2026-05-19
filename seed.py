import uuid
import random
from datetime import datetime, timedelta

import numpy as np
from faker import Faker

from database import SessionLocal, engine, Base
from models import Patient, Appointment

fake = Faker()

# -----------------------------------
# CREATE TABLES IF THEY DON'T EXIST
# -----------------------------------
Base.metadata.create_all(bind=engine)

# -----------------------------------
# PATIENT GENERATION
# -----------------------------------

def generate_patients(num_patients=300):
    patients = []

    for _ in range(num_patients):
        patient_id = str(uuid.uuid4())
        name = fake.name()
        age = random.randint(18, 80)
        primary_issue = random.choice(["Checkup", "Follow-up", "Procedure", "Consultation"])

        # Base no-show rate
        no_show_prob = 0.15

        # Age adjustment
        if age > 60:
            no_show_prob *= 0.7

        # Random gender-like adjustment
        if np.random.random() > 0.5:
            no_show_prob *= 1.2

        # Final uniform adjustment
        no_show_prob *= np.random.uniform(0.8, 1.2)

        # Clamp
        no_show_prob = min(1.0, max(0.0, no_show_prob))

        patients.append(Patient(
            patient_id=patient_id,
            name=name,
            age=age,
            primary_issue=primary_issue,
            no_show_probability=no_show_prob
        ))

    return patients


# -----------------------------------
# APPOINTMENT GENERATION
# -----------------------------------

APPOINTMENT_TYPES = {
    "Checkup": {"base": 20, "var": 10},
    "Follow-up": {"base": 15, "var": 5},
    "Procedure": {"base": 45, "var": 25},
    "Consultation": {"base": 30, "var": 15},
}

TIME_SLOTS = [
    "9:00AM", "10:00AM", "11:00AM",
    "1:00PM", "2:00PM", "3:00PM", "4:00PM"
]


def generate_appointments(patients, num_days=60):
    appointments = []

    start_date = datetime.today().date()

    for day_offset in range(num_days):
        current_date = start_date + timedelta(days=day_offset)
        day_of_week = current_date.strftime("%A")
        is_weekend = day_of_week in ["Saturday", "Sunday"]

        for slot in TIME_SLOTS:
            # Fewer appointments on weekends
            num_appts = random.randint(0, 1) if is_weekend else random.randint(0, 3)

            for _ in range(num_appts):
                patient = random.choice(patients)
                appt_type = patient.primary_issue
                info = APPOINTMENT_TYPES[appt_type]

                scheduled = info["base"]
                actual = max(10, info["base"] + random.randint(-info["var"], info["var"]))

                # No-show logic
                no_show_prob = patient.no_show_probability

                if slot in ["3:00PM", "4:00PM"]:
                    if random.random() > no_show_prob * 1.3:
                        no_show_prob = min(1.0, no_show_prob * 1.2)

                showed_up = random.random() >= no_show_prob

                appointments.append(Appointment(
                    appointment_id=str(uuid.uuid4()),
                    date=current_date,
                    day_of_week=day_of_week,
                    time_slot=slot,
                    patient_id=patient.patient_id,
                    patient_age=patient.age,
                    appointment_type=appt_type,
                    scheduled_duration=scheduled,
                    actual_duration=actual,
                    showed_up=showed_up,
                    duration_difference=actual - scheduled
                ))

    return appointments


# -----------------------------------
# MAIN SEED FUNCTION
# -----------------------------------

def seed_database():
    db = SessionLocal()

    print("Clearing existing data...")
    db.query(Appointment).delete()
    db.query(Patient).delete()
    db.commit()

    print("Generating patients...")
    patients = generate_patients()
    db.add_all(patients)
    db.commit()

    print("Generating appointments...")
    appointments = generate_appointments(patients)
    db.add_all(appointments)
    db.commit()

    print("Seeding complete.")
    db.close()


if __name__ == "__main__":
    seed_database()
