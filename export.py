import pandas as pd
from database import SessionLocal
from models import Appointment

def export_appointments_to_csv():
    db = SessionLocal()

    print("Loading appointments from database...")
    appointments = db.query(Appointment).all()

    print(f"Total appointments loaded: {len(appointments)}")


    data = []
    for appt in appointments:
        data.append({
            "appointment_id": appt.appointment_id,
            "date": appt.date,
            "day_of_week": appt.day_of_week,
            "time_slot": appt.time_slot,
            "patient_id": appt.patient_id,
            "patient_age": appt.patient_age,
            "appointment_type": appt.appointment_type,
            "scheduled_duration": appt.scheduled_duration,
            "actual_duration": appt.actual_duration,
            "showed_up": appt.showed_up,
            "duration_difference": appt.duration_difference
        })

    df = pd.DataFrame(data)

    print("Exporting to appointments.csv...")
    df.to_csv("appointments.csv", index=False)

    print("Export complete. File saved as appointments.csv")

    db.close()


if __name__ == "__main__":
    export_appointments_to_csv()
