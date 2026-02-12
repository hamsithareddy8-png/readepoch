from fastapi import FastAPI, Depends, HTTPException, Header
from dotenv import load_dotenv
import os

load_dotenv()
app = FastAPI()

API_KEY = os.getenv("API_KEY")

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

@app.get("/")
def home():
    return {"message": "Hello, World!"}

@app.get("/secure", dependencies=[Depends(verify_api_key)])
def secure_endpoint():
    return {"message": "Access granted!"}
