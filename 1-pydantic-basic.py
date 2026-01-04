from pydantic import BaseModel,Field,EmailStr,AnyUrl
from typing import List, Optional, Dict,Annotated

class Patient(BaseModel):
    name : Annotated[str, Field(description="Full name of the patient", min_length=1, max_length=100,examples=["John Doe", "Jane Smith"])]
    email: EmailStr
    linkdin: AnyUrl
    weight: Annotated[Optional[int], Field(gt=0, lt=150,default=50, description="Weight of the patient in kg", examples=[70, 50, 30])]
    age: Annotated[float, Field(..., gt=0, lt=60,strict=True, description="Age of the patient in years", examples=[25, 40, 75])]
    alergies: Optional[List[str]] = None
    married: bool = False  # Default value set to False
    contacts: Optional[Dict[str, str]] = None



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
    "name": "John Doe",
    "linkdin": "https://www.linkedin.com/in/tM2t3/",
    "email": "tM2t3@example.com",
    "age": 30,
    "alergies": ["Peanuts", "Dust"]
    # "married": True
}

patient1 = Patient(**patient_details)

update_patient_data(patient1)

