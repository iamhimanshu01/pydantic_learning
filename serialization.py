from pydantic import BaseModel

class Address(BaseModel):
    pincode: str
    city: str
    state: str

class Patient(BaseModel):
    name: str
    age: int
    gender: str
    address: Address

address_info = {"pincode": "123456", "city": "New York", "state": "NY"}

address1  = Address(**address_info)

patient_info = {"name": "John Doe", "age": 30, "gender": "Male", "address": address1}
patient = Patient(**patient_info)

print(patient.name)
print(patient.age)
print(patient.gender)
print(patient.address.pincode)
print(patient.address.city)
print(patient.address.state)

temp = patient.model_dump(include={'name', 'age'})
print(type(temp))
print(temp)