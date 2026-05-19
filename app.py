from database import SessionLocal, engine, Base
from models import Patient, Appointment


Base.metadata.create_all(bind=engine)

def load_data():
    db = SessionLocal()

    print("\nLoading patients...")
    patients = db.query(Patient).all()
    print(f"Total patients: {len(patients)}")

    print("\nLoading appointments...")
    appointments = db.query(Appointment).all()
    print(f"Total appointments: {len(appointments)}")

    # Optional: sample
    if patients:
        print("\nSample Patient:")
        print(vars(patients[0]))

    if appointments:
        print("\nSample Appointment:")
        print(vars(appointments[0]))

    db.close()


if __name__ == "__main__":
    load_data()
