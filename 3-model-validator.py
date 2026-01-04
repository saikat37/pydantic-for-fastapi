from pydantic import BaseModel,Field,EmailStr,AnyUrl,model_validator
from typing import List, Optional, Dict,Annotated

class Patient(BaseModel):
    name : str
    email: EmailStr
    linkdin: AnyUrl
    weight: float = 50
    age: int = 30
    alergies: List[str]
    married: bool  = False
    contacts: Optional[Dict[str, str]] = None

    # We can use model_validator to perform validations that depend on multiple fields
    # for example we can check if the patient age is more than 60 years then must provide emergency contact
    @model_validator(mode='after')
    def check_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contacts:
                raise ValueError("Patients over 60 years old must provide an emergency contact.")
        return model



def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.alergies)
    print(patient.married)
    print(patient.email)
    print(patient.linkdin)
    print(patient.weight)
    print("Patient data updated successfully.")


patient_details = {
    "name": "saikat santra",
    "linkdin": "https://www.linkedin.com/in/tM2t3/",
    "email": "tM2t3@hdfcbank.com",
    "age": 80,
    "alergies": ["Peanuts", "Dust"],
    "contacts": {"mob": "858540", "emergency": "858541"}
    # "married": True
}

patient1 = Patient(**patient_details)

update_patient_data(patient1)

