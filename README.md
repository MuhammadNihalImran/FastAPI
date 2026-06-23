# FastAPI Patient Management API

A Python tutorial and API implementation demonstrating the core features of FastAPI and Pydantic. It provides example endpoints for managing patient records locally via a JSON database, illustrating input validation, data serialization, custom validators, and computed fields.

## Features

- **FastAPI Endpoints**: Implementation of RESTful GET, POST, PUT, and DELETE operations.
- **Query & Path Parameters**: Real-world sorting, filtering, and path-based routing.
- **Pydantic Validation**: Runtime type verification, email validation (`EmailStr`), and URL formatting (`AnyUrl`).
- **Custom Validators**: Use of `@field_validator` and `@model_validator` for customized validation logic.
- **Computed Fields**: Deriving properties like BMI and health verdicts dynamically using `@computed_field`.
- **Data Serialization**: Demonstrations of model dump strategies (`model_dump`, `model_dump_json`) with field inclusion/exclusion.
- **Mock Database**: Reading and writing mock data locally in JSON format.

## Tech Stack

- **Framework**: FastAPI
- **Web Server (ASGI)**: Uvicorn
- **Data Validation**: Pydantic
- **Programming Language**: Python 3
- **Data Format**: JSON (mock database)

## Project Structure

- `1_main.py`: Basic FastAPI startup with a Hello World and About route.
- `2_reload_json_data.py`: Example demonstrating how to read/load local JSON files.
- `3_path_parameter.py`: Retrieves a patient record by ID path parameter.
- `4_Query_parameter.py`: Endpoint sorting patient data by query parameters (`sort_by`, `order`).
- `5_why_pydantic.py`: Simple demonstration showing why runtime validation is needed.
- `6_pydantic.py`: Implementation of Pydantic schemas with standard validation constraints.
- `7_field_validator.py`: Demonstrates multi-field and specific field validation logic.
- `8_computed_field.py`: Shows how to implement computed properties inside schemas.
- `9_nested_model.py`: Example demonstrating nested Pydantic models.
- `10_serialization.py`: Guide to serializing/deserializing models and exporting specific fields.
- `11_Create_data.py`: POST API endpoint to validate input and save new patient data.
- `12_update_data.py`: PUT API endpoint supporting partial patient record updates.
- `13_delete_data.py`: DELETE API endpoint removing patient records by ID.
- `patients.json`: Mock database file storing patient records.

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv myenv
   ```

2. Activate the virtual environment:
   - **Windows**:
     ```cmd
     myenv\Scripts\activate
     ```
   - **Linux/macOS**:
     ```bash
     source myenv/bin/activate
     ```

3. Install required libraries:
   ```bash
   pip install fastapi uvicorn pydantic email-validator
   ```

## Environment Variables

No environment variables are required for this project.

## Running the Project

To run a specific API endpoint, pass the corresponding file name to Uvicorn.

### Development Mode (Auto-Reload)
```bash
uvicorn 12_update_data:app --reload
```

### Production Mode
```bash
uvicorn 12_update_data:app --host 0.0.0.0 --port 8000
```

## Usage

1. Start the server (e.g., `uvicorn 12_update_data:app --reload`).
2. Access the interactive API documentation:
   - Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   - ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
3. Interact with the endpoints by sending HTTP requests using Swagger UI, curl, or a REST client.

## Screenshots

No screenshots are available in this project repository.

## API / Database

### Database Schema
Data is persisted in the `patients.json` file. Each patient entry uses a unique string ID as its key, mapped to the following attributes:

- `name` (string): Full name of the patient.
- `city` (string): City of residence.
- `age` (integer): Must be between 1 and 149.
- `gender` (string): Acceptable values are `Male`, `Female`, or `Other`.
- `height` (float): Height of the patient in centimeters.
- `weight` (float): Weight of the patient in kilograms.
- `bmi` (float, computed): BMI calculated as $\text{weight} / (\text{height}/100)^2$.
- `verdict` (string, computed): Categorized based on BMI (`Underweight`, `Normal weight`, `Overweight`, `Obesity`).

### Endpoints
- `GET /`: Home endpoint welcoming the user.
- `GET /patients/{patient_id}`: Fetch details for a specific patient.
- `GET /sort`: Sort patient lists (valid query parameters: `sort_by` matching `height`, `weight`, or `bmi`; `order` matching `asc` or `desc`).
- `POST /create`: Create a new patient record (validates uniqueness of ID and fields).
- `PUT /update/{patient_id}`: Partially update an existing patient record.
- `DELETE /delete/{patient_id}`: Remove a patient record.

## Deployment

Deployment steps are not configured for this project.

## Troubleshooting

- **Missing Email Validation Dependency**: Pydantic's `EmailStr` type requires the `email-validator` library. Install it using `pip install email-validator` or `pip install "pydantic[email]"`.
- **Indentation Issue in `8_computed_field.py`**: The `@computed_field` decorator and its method in `8_computed_field.py` are defined outside the `Patient` class. To run the script successfully, indent lines 15–19 to place them inside the `Patient` class definition.
- **Invalid Field Validation during PUT**: When updating records, the API normalizes the gender value to title case. Providing invalid enum options will trigger a 422 Validation Error.
