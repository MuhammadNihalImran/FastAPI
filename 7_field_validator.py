from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,ValidationError,model_validator
from typing import List, Dict , Optional,Annotated


class Patient(BaseModel):
    name: str
    age: int 
    email: EmailStr
    linkedin: AnyUrl
    weight: bool
    married: bool
    allergies:Optional[List[str]]
    contact_info: Dict[str, str]

    @model_validator(mode="after")
    def validate_patient(cls, values):
        if values.age > 60 and 'emergency_contact' not in values.contact_info:
            raise ValueError("Patients over 60 must have an emergency contact in contact_info")
        return values

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        valid_domains = ["hdfc.com","icici.com"]
        domain = value.split("@")[-1]
        if domain not in valid_domains:
            raise ValueError(f"Email domain must be one of {valid_domains}")
        return value
    
    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        return value.title()  # Convert name to title case

    @field_validator("age", mode="before") # mode = 'after' or 'before' or 'wrap'
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 120:
            return value
        else:
            raise ValueError("Age must be between 1 and 120")
    
patient_data = {
    "name": "Alice",
    "age": 30,
    "weight": 150.5,
    "email": "hdfc@hdfc.com",
    "linkedin": "https://www.linkedin.com/in/alice",
    "married": True,
    "allergies": ["pollen", "dust"],
    "contact_info": {"email": "alice@example.com"}
}