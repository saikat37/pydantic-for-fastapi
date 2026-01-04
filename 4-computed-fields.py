from pydantic import BaseModel,Field,EmailStr,AnyUrl, computed_field
from typing import List, Optional, Dict,Annotated

class Patient(BaseModel):
    name : str
    email: EmailStr
    linkdin: AnyUrl
    weight: float = 50 # in kg
    height: float = 1.73 # in meters
    age: int = 30
    alergies: List[str]
    married: bool  = False
    contacts: Optional[Dict[str, str]] = None

    ## sometimes we need to have some fields that are computed based on other fields
    ## for example we can have a computed field for BMI (Body Mass Index) based on weight and height
    @computed_field
    def bmi(self) -> float:  # make sure the function name will be the field name 
        return round(self.weight / (self.height ** 2), 2)



def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.alergies)
    print(patient.married)
    print(patient.email)
    print(patient.linkdin)
    print(patient.weight)
    print("BMI: ",patient.bmi)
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

