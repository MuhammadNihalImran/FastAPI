from fastapi import FastAPI,Query,HTTPException
import json
app = FastAPI()

def  load_patients_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data

@app.get("/")
def hello_world():
    return {"message": "Hello, World!"}

@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="sort on the basis of height,weight and bmi", example="height"),
                  order: str = Query("asc", description="sort order: asc or desc", example="asc")):
    data = load_patients_data()
    validate = ["height", "weight", "bmi"]

    if sort_by not in validate:
        raise HTTPException(status_code=400, detail=f"Invalid field select from {validate}")
    
    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order select from ['asc', 'desc']")
    
    sorted_data = sorted(
    data.items(),
    key=lambda x: x[1].get(sort_by, 0),
    reverse=(order == "desc")
) 
    return sorted_data
    