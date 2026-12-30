# data validation using pydantic
from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: str = Field(max_length= 15)
    email: EmailStr
    linkedin_url: Optional[AnyUrl] = None
    age: int
    weight: Annotated[float, Field(gt=0, strict=True)]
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


patient_info = {"name": "John Doe", "age": 30, "email": "john.doe@example.com", "weight": 70.5,  "allergies": ["peanuts"], "contact_details": { "phone": "123-456-7890"}}
patient = Patient(**patient_info)


update_patient(patient)