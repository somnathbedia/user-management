from fastapi import FastAPI,Path,HTTPException,Query,Request
import json
from utilities import load_user

app = FastAPI()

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
