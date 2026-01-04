from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class Patient(BaseModel):
    name : str
    age : int 
    address : Address  # Nested model


# Better organization of related data (e.g., vitals, address, insurance)

# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)

# Readability: Easier for developers and API consumers to understand

# Validation: Nested models are validated automatically—no extra work needed



Patient_address= {"street": "123 Main St", "city": "Springfield", "zip_code": "12345"}
address1= Address(**Patient_address)

patient_details = {
    "name": "John Doe",
    "age": 30,
    "address": address1
}

patient1 = Patient(**patient_details)
print(patient1)
print(patient1.name)  # Accessing top-level field
print(patient1.age)   # Accessing top-level field
print(patient1.address.city)  # Accessing nested model field
print(patient1.address.zip_code)  # Accessing nested model field


