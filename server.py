from fastapi import FastAPI,status,HTTPException,Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse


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
print("Server Stared")

class GlobalExeception(Exception):
    def __init__(self,name:str):
        self.name=name


class response(BaseModel):
    status:int
    success:bool
    message:str
    data:str
    
class User (BaseModel):
    name:str

@app.exception_handler(GlobalExeception)
def user_not_found_handler(request:Request,exc:GlobalExeception):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error"
        }
    )

@app.get("/",response_model=response)
def home():
    return {
        "status":201,
        "success":True,
        "message":"Done",
        "data":"yes"
        
    }
    
@app.put("/{id}")
def udpate(id:int,user:User):
    if id!=1:
        raise HTTPException(
            status_code=404,
            detail="NotFound",
            
        )
    return {
        "id":id,
        "user":user
    }


@app.delete("/delete/{id}")
def delete(id:int):
    print("hes")
    print(id)
    if id!=1:
        raise GlobalExeception(f"id :- {id} Not Found")
    
    return {
        "success":False
    }