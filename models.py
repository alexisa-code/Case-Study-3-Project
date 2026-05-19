from sqlalchemy import Column, String, Integer, Float, Boolean, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# -----------------------------
# PATIENT
# -----------------------------

class Patient(Base):
    __tablename__ = "patients"

    patient_id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    primary_issue = Column(String, nullable=False)
    no_show_probability = Column(Float, nullable=False)

    # Relationship to appointments
    appointments = relationship("Appointment", back_populates="patient")


# -----------------------------
# APPOINTMENT 
# -----------------------------

class Appointment(Base):
    __tablename__ = "appointments"

    appointment_id = Column(String, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    day_of_week = Column(String, nullable=False)
    time_slot = Column(String, nullable=False)

    patient_id = Column(String, ForeignKey("patients.patient_id"))
    patient_age = Column(Integer, nullable=False)
    appointment_type = Column(String, nullable=False)

    scheduled_duration = Column(Integer, nullable=False)
    actual_duration = Column(Integer, nullable=False)
    showed_up = Column(Boolean, nullable=False)
    duration_difference = Column(Integer, nullable=False)

    # Relationship back to patient
    patient = relationship("Patient", back_populates="appointments")
