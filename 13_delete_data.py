from fastapi import FastAPI
from fastapi.responses import JSONResponse
import json
app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        return json.load(f)
    
def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f, indent=4)

app.get("/")
def read_root():
    return {"message": "Welcome to the Patient API!"}

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()

    if patient_id not in data:
        return JSONResponse(status_code=404, content={"message": "Patient not found."})

    del data[patient_id]

    save_data(data)
    return JSONResponse(status_code=200, content={"message": "Patient deleted successfully."})