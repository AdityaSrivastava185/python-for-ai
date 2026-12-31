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