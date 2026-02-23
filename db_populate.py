from azure.cosmos import CosmosClient
import os 

URL =os.getenv("URL")
KEY =os.getenv("KEY")

client = CosmosClient(URL, credential=KEY)
 
database = client.get_database_client("student_info")
container = database.get_container_client("students")
 
data = [
    {"id": "1", "name": "Aman",  "class": "10", "age": 15, "section": "A"},
    {"id": "2", "name": "Riya",  "class": "10", "age": 16, "section": "B"},
    {"id": "3", "name": "Karan", "class": "9",  "age": 14, "section": "A"},
    {"id": "4", "name": "Neha",  "class": "9",  "age": 15, "section": "C"},
    {"id": "5", "name": "Rahul", "class": "8",  "age": 13, "section": "A"},
    {"id": "6", "name": "Sneha", "class": "8",  "age": 14, "section": "B"}
]
 
for item in data:
    container.create_item(body=item)
 
print("Inserted successfully!")
 