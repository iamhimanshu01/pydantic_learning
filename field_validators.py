from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: str 
    email: EmailStr
    age: int
    weight: float
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icic.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError(f"Email domain must be one of {valid_domains}")
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):

        return value.upper()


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


patient_info = {"name": "John Doe", "age": 30, 'email': 'abc@hdfc.com', "weight": 70.5,  "allergies": ["peanuts"], "contact_details": { "phone": "123-456-7890"}}
patient = Patient(**patient_info)


update_patient(patient)