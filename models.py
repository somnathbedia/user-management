from pydantic import BaseModel,EmailStr,Field
from typing import Dict,Annotated

class User(BaseModel):
    id:Annotated[int,Field(...,description='ID of the user',examples=1)]
    name:Annotated[str,Field(...,description="Name od the user",examples='John Doe')]
    age:Annotated[int,Field(...,description="Age of the user",gt=0,lt=125)]
    email:EmailStr
    city:Annotated[str,Field(...,description="User's City",examples='New York')]
    skills:list
    is_active:bool