from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: str
    age: int
    weight: float
    height: float
    married: Optional[bool] = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2),2)
        return bmi

patient_info = {
    'name': 'aman',
    'email': 'hello@hdfc.com',
    'age': 12,
    'weight': 77.12,
    'height': 1.24,
    'married': False,
    'allergies': ['allergy1', 'allergy2'],
    'contact_details' : {
        'email': 'patient1@gmail.com'
    }
}

patient1 = Patient(**patient_info)

def insert_patient_details(patient: patient_info):
    print(patient.name)
    print(patient.age)
    print(f"bmi- {patient.calculate_bmi}")
    print("data has been addded in database")

insert_patient_details(patient1)