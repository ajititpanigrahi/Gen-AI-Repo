#import FastAPI
#FastAPI is the predefined class , used to develop "API Calls" GET,POST,PUT,DELETE, .......
from fastapi import FastAPI

#import BaseModel
#define rules and regulations like if Employee class has Name (it should be string)
# sal(it should be int or flot) , id (should be string) also called as Schema
# BaseModel is used to define the schema
# in pydantic BaseModel is present
from pydantic import BaseModel

# run app object inside the main.py using uvicorn server as below , and restart the server automatically
# when we do any chane using --reload
# uvicorn main:app --reload (once we hit in windows powershell or cmd automatically one url will generate)
#Example
# (venv) PS D:\AshokIT\GenAgenticAI\GenAIRepo\Agentic_AI\Employees_APIS> uvicorn main:app --reload
# INFO:     Will watch for changes in these directories: ['D:\\AshokIT\\GenAgenticAI\\GenAIRepo\\Agentic_AI\\Employees_APIS']
# INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
# INFO:     Started reloader process [31020] using StatReload
# INFO:     Started server process [12892]
# INFO:     Waiting for application startup.
# INFO:     Application startup complete.
# WARNING:  StatReload detected changes in 'main.py'. Reloading...

# we need to open swagger ( swagger is used to test api calls)
# swagger is a tool , it is used to test all the api calls
# http://127.0.0.1:8000/docs -- it will open all the swagger methods

# instantiate FastAPI
app = FastAPI()

# Define Schema (Rules & Regulations)
class Employee(BaseModel):
    emp_id:int
    emp_name:str
    department:str
    salary:float
    experience:int
    email:str
    is_active:bool

# connect to DB (MongoDB / Oracle / MYSQL / VectorDB)
# Dummy DB use dictionary for employees , key value pairs
#it has 2 dictionaries 1 & 2
employees = [{
     "emp_id":111,
     "emp_name":"Emp1",
     "department":"CSE",
     "salary":10000,
     "experience":1,
     "email":"emp1@gmail.com",
     "is_active":True
    },{
     "emp_id":222,
     "emp_name":"Emp2",
     "department":"IT",
     "salary":20000,
     "experience":1,
     "email":"emp2@gmail.com",
     "is_active":True
    }]

# GET Request
@app.get("/")
def home():
    return {"message":"welcome to Employee CRUD Operations !!!"}

# another GET Request
@app.get("/employees")
def get_all_employees():
    return {
        "total_employees" : len(employees),
        "data": employees
    }

# req param
@app.get("/employee/{emp_id}")
def get_employee(emp_id:int):
    for emp in employees:
        if emp["emp_id"] == emp_id:
            return emp
    return {"message":"Employee Not Found !!!"}


# POST
@app.post("/add-employee")
def add_employee(employee:Employee):
    employees.append(employee.dict())
    return {"message":"Employee Added Successfully !!!","employee":employee}


# PUT (Update)
@app.put("/update-employee/{emp_id}")
def update_employee(emp_id:int,updated_employee:Employee):
    for index,emp in enumerate(employees):
        if emp["emp_id"] == emp_id:
            employees[index] = updated_employee.dict()
            return {"message":"Employee Updated Successfully !!!","updated_data":updated_employee}
    return {"message":"Employee Not Found !!!"}


# DELETE
@app.delete("/delete-employee/{emp_id}")
def delete_employee(emp_id:int):
    for emp in employees:
        if emp["emp_id"] == emp_id:
            employees.remove(emp)
            return {"message":"Employee Removed Successfully !!!"}
    return {"message":"Employee Not Found !!!"}




