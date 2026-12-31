from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pincode: str


class Patient(BaseModel):
    name: str
    gender: str
    age:int
    address: Address

address_dict = {
    'city': 'city1',
    'state': 'state1',
    'pincode': 'pincode1'
}

address1 = Address(**address_dict)

patient_info = {
    'name': 'aman',
    'gender': 'male',
    'age': 12,
    'address': address1
}

patient1 = Patient(**patient_info)

print(f"patient details - {patient1}")
print(f"patient address details - {patient1.address.city}")

temp = patient1.model_dump()
temp2 = patient1.model_dump(include=['name', 'age'])
temp3 = patient1.model_dump(exclude=['name', 'age'])
temp4 = patient1.model_dump(exclude={'address': ['pincode']})
temp5 = patient1.model_dump(exclude_unset = True)

print(f"temp model - {temp}")
print(f"temp2 model- {temp2}")
print(f"temp3 model- {temp3}")
print(f"temp4 model-{temp4}")
print(f"temp5 model - {temp5}")