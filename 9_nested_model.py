from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class User(BaseModel):
    name: str
    age: int
    email: str
    address: Address

address_data = {
    "street": "123 Main St",
    "city": "Anytown",
    "state": "CA",
    "zip_code": "12345"
}

address = Address(**address_data)


user_data = {
    "name": "John Doe",
    "age": 30,
    "email": "john.doe@example.com",
    "address": address_data
}
user = User(**user_data)
print(user.address.city)

