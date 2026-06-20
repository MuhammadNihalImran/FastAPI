from pydantic import BaseModel,EmailStr,computed_field,AnyUrl,Field
from typing import List, Dict , Optional,Annotated

class Patient(BaseModel):
    name: str
    age: int 
    email: EmailStr
    linkedin: AnyUrl
    weight: float
    height: float
    married: bool
    allergies:Optional[List[str]]
    contact_info: Dict[str, str]

@computed_field
@property
def calcualte_bmi(self) -> Optional[float]:
    bmi_value = round(self.weight / (self.height ** 2), 2) 
    return bmi_value 

patient_data = {
    "name": "Alice",
    "age": 30,
    "weight": 150.5,
    "height": 5.5,
    "email": "alice@example.com",
    "linkedin": "https://www.linkedin.com/in/alice",
    "married": True,
    "allergies": ["pollen", "dust"],
    "contact_info": {"email": "alice@example.com"}
}
patient = Patient(**patient_data)
print(patient.calculate_bmi)
    