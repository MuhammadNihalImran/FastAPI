from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List, Dict , optional,Annotated

class Patient(BaseModel):
    name: str
    age: int
    height: float

def insert_into_db(patient: Patient):
    print(patient.name, patient.age, patient.height)

patient_data = {"name": "Alice", "age": 30, "height": 5.5}
patient1 = Patient(**patient_data)

insert_into_db(patient1)

patient_data2 = {"name": "Alice", "age": "thirty", "height": 5.5}
patient2 = Patient(**patient_data2)


class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, 
                               description="Patient's full name",
                               title="Name", example="Alice Smith" )]
    age: int = Field(..., gt=0, lt=120, description="Age must be between 1 and 120")
    email: EmailStr
    linkedin: AnyUrl
    weight: Annotated[float, Field(gt=0, strict=True,)] # not except vale '0' or '123'
    married: Annotated[bool, Field(default=False, description="Marital status of the patient", example=True)]
    allergies: Annotated[optional[List[str]], Field(default=None, max_items=5)]
    contact_info: Dict[str, str]

patient_data = {
    "name": "Alice",
    "age": 30,
    "weight": 150.5,
    "married": True,
    "allergies": ["pollen", "dust"],
    "contact_info": {"email": "alice@example.com"}
}