from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class User(BaseModel):
    name: str
    age: int
    gender: str = 'male'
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

# Serialization
temp = user.model_dump()
print(temp)
print(type(temp))

temp1 = user.model_dump_json()
print(temp1)
print(type(temp1))

temp2 = user.model_dump(include={"name", "email"})
print(temp2)
print(type(temp2))

temp3 = user.model_dump(exclude={'address': ['zip_code']})
temp4 = user.model_dump(exclude_unset=True)
print(temp3)
print(type(temp3))
print(temp4)
print(type(temp4))
# Deserialization
new_user = User.model_validate(temp)
print(new_user.address.city)
