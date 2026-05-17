from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json,bcrypt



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
class GlobalExeception(Exception):
    def __init__(self,message):
        self.message=message
        

@app.exception_handler(GlobalExeception)
def global_exception_handler(request:Request,exc:GlobalExeception):
    return JSONResponse(
        status_code=400,
        content={
            "success":False,
            "message":exc.message
        }
    )
@app.exception_handler(Exception)
def server_exception_handler(request,exc):
    return JSONResponse(
        status_code=500,
        content={
            "success":False,
            "message":"Internal Server Error "
        }
    )    
class UserDet(BaseModel):
    name:str
    password:str
    email:str
class Login (BaseModel):
    email:str
    password:str
    
    

@app.post("/create-user")
def createUser(user:UserDet):
    
    book = False
    print(f"user {user}")
    if book:
        raise GlobalExeception("Something went wrong")
    
    try:
        print("ello")
        userIs=fileRead()
        print(f"user {userIs}")
        hashed=bcrypt.hashpw(user.password.encode("utf-8"),bcrypt.gensalt())
        user.password=hashed.decode("utf-8")
        with open("user.txt", "w") as file:
            json.dump(user.model_dump(), file)
        return JSONResponse({
                "success":True,
                "status":201,
                "message":"User has been created",
                "data":user.model_dump()
            })

    except FileNotFoundError:
           return JSONResponse({
                "success":False,
                "status":404,
                "message":"File Not Found"
            })

@app.post("/login")
def loginUser(user:Login):
    readFile=fileRead()
    if not readFile:
        GlobalExeception("File Not Found")
    # print ("******************888")
    # print(readFile, " 1 ",user)
    if readFile["email"] !=user.email:
       raise GlobalExeception("Email Not registred")
    
    print(" ",readFile["password"], " ",user.password)
    check=bcrypt.checkpw(user.password.encode("utf-8"),readFile["password"].encode("utf-8"))
    if check:
        print("yes")
        raise GlobalExeception("Password doesn't match")
    
    return JSONResponse({
        "success":True,
        "message":"Login Successfully"
    })
    
        
        
        
        
def fileRead():
    try:
        with open("user.txt","r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return False

        
        
        
        

