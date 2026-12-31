from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: str
    age: int
    weight: float
    married: Optional[bool] = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode="after")
    def validate_emergency_contact_number(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('patient age more than 60 should have emergency contact number')
        else:
            return model

patient_info = {
    'name': 'aman',
    'email': 'hello@hdfc.com',
    # 'age': 99,
    'age': 12,
    'weight': 77.12,
    'married': False,
    'allergies': ['allergy1', 'allergy2'],
    'contact_details' : {
        'email': 'patient@gmail.com',
        # 'emergency': '9993838389'
    }
}

patient1 = Patient(**patient_info)

def insert_patient_details(patient: patient_info):
    print(patient.name)
    print(patient.age)
    print("data has been addded in database")

insert_patient_details(patient1)