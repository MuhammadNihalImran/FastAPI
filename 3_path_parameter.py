from fastapi import FastAPI,Path,HTTPException
import json

def load_patients_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data

app = FastAPI()
@app.get("/")
def hello_world():
    return {"message": "Hello, World!"}

@app.get("/patients/{patient_id}")
def get_patient(patient_id: str=Path(..., description="The ID of the patient to retrieve",example="P001")):
    data = load_patients_data()
    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(status_code=404, detail="Patient not found") 