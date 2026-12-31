from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

# step-1
class Patient(BaseModel):
    # name: str = Field(max_length = 50)
    name: Annotated[str, Field(max_length = 50, title='name of the patient',description='the name of the person upto 50 char', example=['aman', 'tushar'])]
    email: EmailStr
    socialUrl: Optional[AnyUrl] = None
    age: int
    weight: float = Field(gt=0, lt=70)
    iskid: bool
    married: Annotated[Optional[bool], Field(title='is patient married or not?', description='the default value is false')] = False
    allergies: List[str] = Field(max_length = 3)
    contact_details: Dict[str, str]

# step-2
patient_info = {
    'name': 'aman',
    'email': 'email@gmail.com',
    'age': 12,
    'weight': 38.34,
    'iskid': True,
    'allergies': ['allergy1', 'allergy2'],
    'contact_details' : {
        'email': 'hellow@gmail.com',
    }
}

patient1 = Patient(**patient_info)

# step-3
def insert_patient(patient: patient_info):
    print(patient.name)
    print(patient.socialUrl)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient1.married)
    print("data has been inserted")

insert_patient(patient1)