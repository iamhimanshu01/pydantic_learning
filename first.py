# type validation using pydantic
from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: str = Field(max_length= 15)
    age: int
    weight: float
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]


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


patient_info = {"name": "John Doe", "age": 30, "weight": 70.5,  "allergies": ["peanuts"], "contact_details": {"email": "john.doe@example.com", "phone": "123-456-7890"}}
patient = Patient(**patient_info)


update_patient(patient)
