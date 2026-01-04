from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class Patient(BaseModel):
    name : str
    age : int 
    address : Address  # Nested model


Patient_address= {"street": "123 Main St", "city": "Springfield", "zip_code": "12345"}
address1= Address(**Patient_address)

patient_details = {
    "name": "John Doe",
    "age": 30,
    "address": address1
}

patient1 = Patient(**patient_details)

# we can conver the pydantic model to a dictionary or json easily
patient_dict = patient1.model_dump()  # Convert to dictionary
print("Patient as dict:", patient_dict)
print(type(patient_dict))

print("____________________________________________________")

patient1_json = patient1.model_dump_json()  # Convert to JSON
print("Patient as JSON:", patient1_json)
print(type(patient1_json))

print("____________________________________________________")  

# we also can convert the dictionary of specific fields
partial_patient_dict = patient1.model_dump(include={'name', 'address'})  # Include only name and address
print("Partial Patient as dict:", partial_patient_dict)

# we can also exclude specific fields
partial_patient_dict_exclude = patient1.model_dump(exclude={'age'})  # Exclude age
print("Partial Patient as dict (excluding age):", partial_patient_dict_exclude)

print("____________________________________________________")
#exclude unset fields : when user havenot provided value for optional fields . then  while saving we can exclude those fields
exclude_unset_dict = patient1.model_dump(exclude_unset=True)
print("Patient as dict (excluding unset fields):", exclude_unset_dict)

