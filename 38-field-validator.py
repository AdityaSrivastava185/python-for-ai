from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: str
    age: int
    weight: float
    married: Optional[bool] = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email', mode='after')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icic.com']
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('the domain is not valid, please enter the email with valid domain name')
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode="before")
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            print("please enter the valied age")
            return  

patient_info = {
    'name': 'aman',
    'email': 'hello@hdfc.com',
    'age': 13,
    'weight': 77.12,
    'married': False,
    'allergies': ['allergy1', 'allergy2'],
    'contact_details' : {
        'email': 'patient@gmail.com'
    }
}

patient1 = Patient(**patient_info)

def insert_patient_details(patient: patient_info):
    print(patient.name)
    print(patient.age)
    print("data has been addded in database")

insert_patient_details(patient1)