from pydantic import BaseModel, Field, computed_field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: str = Field(max_length= 15)
    age: int
    weight: float
    height: float
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]


    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = self.weight / (self.height ** 2)
        return round(bmi, 2)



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
    print('BMI', patient.calculate_bmi)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


patient_info = {"name": "John Doe", "age": 30, "weight": 70.5, "height": 1.75, "allergies": ["peanuts"], "contact_details": {"email": "john.doe@example.com", "phone": "123-456-7890"}}
patient = Patient(**patient_info)


update_patient(patient)