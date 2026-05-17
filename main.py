from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
   allow_origins=[
    "http://localhost:5500",
    "http://127.0.0.1:5500"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Tea(BaseModel):
    id:int
    name:str
    origin:str
    

teas:List[Tea]=[]



@app.get("/")
def read_root():
    print("Url ")
    return {"message":"welcome to tea house"}

@app.get("/teas")
def get_teas():
    return teas


@app.post("/teas")
def add_tea(tea:Tea):
    print(tea)
    teas.append(tea)
    return teas

@app.put("/teas/{tea_id}")
def update_tea(tea_id:int, updated_tea:Tea):
    for index,tea in enumerate(teas):
        if tea.id==tea_id:
            teas[index]=updated_tea
            return updated_tea
    
    return {"Error : Tea not Found"}
    
        
@app.delete("/teas/{tea_id}")
def delete_tea(tea_id:int):
    for index,tea in enumerate(teas):
        if tea.id==tea._id:
            deleted= teas.pop(index)
            return deleted
    return {"Error ": "Tea not found"}


@app.get("/users")
def get_user(name):
    return {"My Name : ",name}