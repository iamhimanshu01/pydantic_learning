from pydantic import BaseModel, Field, model_validator
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: str = Field(max_length= 15)
    age: int
    weight: float
    height: float
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode= 'after')

    def validate_emergency_contact(cls, values):
        if values.age > 60 and 'emergency_contact' not in values.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return values


def insert_patient(patient: Patient) -> None:
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


def update_patient(patient: Patient) -> None:
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


patient_info = {"name": "John Doe", "age": 65, "weight": 70.5, 'height': 1.75, "allergies": ["peanuts"], "contact_details": {"emergency_contact": "456389", "phone": "123-456-7890"}}
patient = Patient(**patient_info)


update_patient(patient)