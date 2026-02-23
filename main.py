from fastapi import FastAPI, HTTPException
from azure.cosmos import CosmosClient
import os

# ========================
# Cosmos DB Connection
# ========================
 
URL =os.getenv("URL")
KEY =os.getenv("KEY")

client = CosmosClient(URL, credential=KEY)
 
database = client.get_database_client("student_info")
container = database.get_container_client("students")

 
app = FastAPI()
 
 
# ========================
# POST → Add student
# ========================
@app.post("/students")
def add_student(student: dict):
    container.create_item(body=student)
    return {"message": "Student added successfully"}
 
 
# ========================
# GET → Get all students
# ========================
@app.get("/students")
def get_all_students():
    items = list(container.read_all_items())
    return items
 
 
# ========================
# GET → Get by id
# ========================
@app.get("/students/{id}")
def get_student(id: str):
    try:
        item = container.read_item(item=id, partition_key=id)
        return item
    except:
        raise HTTPException(404, "Student not found")
 
 
# ========================
# PUT → Update student
# ========================
@app.put("/students/{id}")
def update_student(id: str, data: dict):
    try:
        old = container.read_item(item=id, partition_key=id)
        old.update(data)
        container.replace_item(item=id, body=old)
        return {"message": "Updated successfully"}
    except:
        raise HTTPException(404, "Student not found")
 
 
# ========================
# DELETE → Delete student
# ========================
@app.delete("/students/{id}")
def delete_student(id: str):
    try:
        container.delete_item(item=id, partition_key=id)
        return {"message": "Deleted successfully"}
    except:
        raise HTTPException(404, "Student not found")
 