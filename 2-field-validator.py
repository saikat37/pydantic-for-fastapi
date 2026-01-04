from pydantic import BaseModel,Field,EmailStr,AnyUrl,field_validator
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

    # for example we need to check if the email is from a specific domain (@icicibank.com and @hdfcbank.com)
    # we can impoport field validator from pydantic and use it here

    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        allowed_domains = ['icicibank.com', 'hdfcbank.com']
        domain = value.split("@")[-1]
        if domain not in allowed_domains:
            raise ValueError(f"Email domain '{domain}' is not allowed. Allowed domains are: {', '.join(allowed_domains)}")
        return value
    

    # Similarly, we can add more validators for other fields if needed
    # We can add field validator for any kind of transformations or validations
    # for example we can add a validator to ensure the first letter of the name is capitalized

    @field_validator('name')
    @classmethod
    def capitalize_name(cls, value):
        return value.title()
    

    # Important: we can send the value to the validator before or after type conversion
    # by default it is after type conversion
    @field_validator('age', mode='before')
    @classmethod    
    def validate_age(cls, value):
        if isinstance(value, str):
            value = int(value)
        if value <= 0 or value >= 150:
            raise ValueError("Age must be between 0 and 100 years")
        return value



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
    "age": 30,
    "alergies": ["Peanuts", "Dust"]
    # "married": True
}

patient1 = Patient(**patient_details)

update_patient_data(patient1)

