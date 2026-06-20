from fastapi import FastAPI
import json

app = FastAPI()

def reload_patients_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data

@app.get("/")
def hello_world():
    return {"message": "Hello, World!"}

@app.get("/view")
def view_patients():
    data = reload_patients_data()
    return data