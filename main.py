from fastapi import FastAPI,Path,HTTPException,Query,Request
from fastapi.responses import JSONResponse
import json
from utilities import load_user,save_data

from pydantic import BaseModel,EmailStr,Field
from typing import Dict,Annotated

app = FastAPI()

class User(BaseModel):
    id:Annotated[int,Field(...,description='ID of the user',examples=1)]
    name:Annotated[str,Field(...,description="Name od the user",examples='John Doe')]
    age:Annotated[int,Field(...,description="Age of the user",gt=0,lt=125)]
    email:EmailStr
    city:Annotated[str,Field(...,description="User's City",examples='New York')]
    skills:list
    is_active:bool

@app.get("/")
def home():
    return {"message":"Hello world"}

@app.get("/api/v1/users")
def users():
    return load_user()

@app.get("/api/v1/users/view/{user_id}")
def view_user(user_id: int = Path(Description="This is the id of user",Example=1,ge=1)):
    data = load_user()
    for user in data:
        if user['id'] == user_id:
            return user
    raise HTTPException(status_code=404,detail='User not found')
    

@app.get("/filter")
def filter_user(city: str = Query(...,description="filter on the basis of City")):
    data = load_user()
    for user in data:
        if user["city"] == city:
            return user
    raise HTTPException(status_code=404,detail="No user belongs to the mentioned city")

@app.put("/api/v1/users/update_city/{user_id}")
async def  update_city(request:Request,user_id: int = Path(Description="This is the id of user",Example=1,ge=1)):
    data = await request.json()
    users = load_user()

    for user in users:
        if user["id"] == user_id:
            user["city"]=data["city"]
            print(user)
        
    # print(data)
    return {"message":"User city updated"}

@app.post('/create')
async def create_user(user:User):

    # load the existing data
    data = load_user()
    #check is the user already exist
    for u in data:
        if u["id"] == user.id:
            raise HTTPException(status_code=400, detail="User already exists")
    # New user add to database
    data.append(user.model_dump())

    # save into the json file
    save_data(data)

    return JSONResponse(status_code=201,content={'message':'user created successfully!'})   