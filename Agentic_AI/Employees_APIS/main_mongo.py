#FastAPI is the predefined class , it is used to develop API call Ex. GET,POST,PUT,DELETE ....
# fastapi (devlope api calls)
from fastapi import FastAPI

#BaseModel is the predefined class , used to define Sechema (Rules & Regulations)
from pydantic import BaseModel

# keeping the constraints i.e. let's say only returning salaries:[10000,20000,30000,40000] from Employee table
# so we can use typing
# if we have 3 tables Employees , Department and Students , only we want to return Employees data than
# we can use typing (fast API)
# typing , used to define structure of response
from typing import List

# In order to connect to Mongo DB we need some libraries that is motor libraries
# motor (used to make async calls with the db)
# AsyncIOMotorClient is the predefinded class available in the motor library , used to make async calls
# Aysnc call (let's say we have 4 calls coming from request, each request will not impact to other request , is called Async calls)
from motor.motor_asyncio import AsyncIOMotorClient

# instantiate FastAPI
# app object, used to develop  GET,POST,PUT,DELETE,... @app.get(). @app.post().@app.put().@app.delete(),...
app = FastAPI()

# ----------------------------------
# MongoDB Connection
# https://www.mongobb.com/cloud/atlas/register
# ----------------------------------

# mongodb+srv://admin:<db_password>@agenticai.8uixozn.mongodb.net/
# "mongodb+srv://admin:admin@vpro.8emuw4v.mongodb.net/?appName=VPRO"
MONGO_URL = "mongodb+srv://admin:admin@agenticai.8uixozn.mongodb.net/"

# In MongoDB we have below ready-meddy functions - methods
# find() -- read all documents/employees/objects
# insertOne() -- insert new document (new record)
# updateOne() -- used to update single record
# deleteOne() -- delete single record
# like this lot of in-built methods are there

#connect to Mongo DB and make Async calls
client = AsyncIOMotorClient(MONGO_URL)
#create "company_db" "abc_db"
db = client["company_db"]
# inside company_db we can create employees table collection(table)
# employees table associated with a table is collection
collection = db["employees"]

# ----------------------------------
# Employee BaseModel here it is schema (means it will follow some rules and regulations)
# emp_id must be int, emp_name should be str, dept should be str, sal should be float
# my-schema (rules & regulations) surrounding with Employee class
# ----------------------------------
class Employee(BaseModel):
    emp_id: int
    emp_name: str
    department: str
    salary: float


# ----------------------------------
# Home API
# here endpoint we defined is root
# ----------------------------------
@app.get("/")
def home():
    return {"message": "Employee CRUD API with MongoDB 🚀"}


# ----------------------------------
# POST Employee
# here endpoint is employees
# ----------------------------------
@app.post("/employees")
async def add_employee(employee: Employee):

# the data we received from UI is stored into employee object
# employee object need to converted into dictionary and once it has converted it will be stored into collection table
# it is mandatory to convert object into dictionary as python don't understand object it understands dict
# here await means after completing insertion operation it will go to next line
    await collection.insert_one(employee.dict())

    return {
        "message": "Employee Added",
        "data": employee
    }


# ----------------------------------
# GET All Employees
# ----------------------------------
@app.get("/employees", response_model=List[Employee])
async def get_all_employees():

    data = []
    # read all the records from employees table and store it in cursor variable
    cursor = collection.find()

 # for each employee record presnet in cusor it will add _id , it is default
    async for emp in cursor:
        emp.pop("_id")   # remove MongoDB internal id
        data.append(emp)

    return data


# ----------------------------------
# GET Single Employee
# ----------------------------------
@app.get("/employees/{emp_id}")
async def get_employee(emp_id: int):

    emp = await collection.find_one({"emp_id": emp_id})

    if emp:
        emp.pop("_id")
        return emp

    return {"message": "Employee Not Found"}


# ----------------------------------
# PUT Update Employee
# ----------------------------------
@app.put("/employees/{emp_id}")
async def update_employee(emp_id: int, updated_employee: Employee):

    result = await collection.update_one(
        {"emp_id": emp_id},
        {"$set": updated_employee.dict()}
    )

    if result.modified_count:
        return {
            "message": "Employee Updated",
            "data": updated_employee
        }

    return {"message": "Employee Not Found"}


# ----------------------------------
# DELETE Employee
# ----------------------------------
@app.delete("/employees/{emp_id}")
async def delete_employee(emp_id: int):

    result = await collection.delete_one({"emp_id": emp_id})

    if result.deleted_count:
        return {"message": "Employee Deleted"}

    return {"message": "Employee Not Found"}

# uvicorn (light weight http server)
# uvicorn main_mongo:app --reload