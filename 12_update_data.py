from fastapi import FastAPI, HTTPException,Path,Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel , Field ,computed_field, field_validator
import json 
from typing import Annotated,Literal,Optional


app = FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(...,description="The unique identifier of the patient",json_schema_extra={"example": "P001"})]
    name: Annotated[str, Field(...,description="The name of the patient",json_schema_extra={"example": "John Doe"})]
    city: Annotated[str, Field(...,description="The city of the patient",json_schema_extra={"example": "New York"})]
    age: Annotated[int, Field(...,gt=0,lt=150,description="The age of the patient",json_schema_extra={"example": 30})]
    gender: Annotated[Literal['Male','Female','Other'], Field(...,description="The gender of the patient",json_schema_extra={"example": "Male"})]
    height: Annotated[float, Field(...,gt=0,description="The height of the patient in centimeters",json_schema_extra={"example": 175.5})]
    weight: Annotated[float, Field(...,gt=0,description="The weight of the patient in kilograms",json_schema_extra={"example": 70.2})]

    @field_validator("gender", mode="before")
    @classmethod
    def normalize_gender(cls, value):
        if isinstance(value, str):
            return value.title()
        return value

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / ((self.height / 100) ** 2), 2)
        return bmi
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"
        
class UpdatePatient(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None)]
    gender: Annotated[Optional[Literal['Male','Female','Other']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None,gt=0)]
    weight: Annotated[Optional[float], Field(default=None,gt=0)]

    @field_validator("gender", mode="before")
    @classmethod
    def normalize_gender(cls, value):
        if isinstance(value, str):
            return value.title()
        return value

def load_data():
    with open('patients.json', 'r') as f:
        return json.load(f)

def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f, indent=4)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Patient API!"}

@app.put("/update/{patient_id}")
def update_patient(patient_id: str, patient_update: UpdatePatient):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found.")

    existing_patient_data = data[patient_id]

    updated_patient_data = patient_update.model_dump(exclude_unset=True)#exaple {"name": "Jane Doe", "age": 28}

    for key, value in updated_patient_data.items():
        existing_patient_data[key] = value
    
    patient_pydantoc_obj = Patient(id=patient_id, **existing_patient_data)
    existing_patient_data = patient_pydantoc_obj.model_dump(exclude=['id'])
    data[patient_id] = existing_patient_data

    save_data(data)
    return JSONResponse(status_code=200, content={"message": "Patient updated successfully.", "patient_id": patient_id})

