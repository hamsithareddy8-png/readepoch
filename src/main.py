from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, World!"}
def greet(name: str):
    return f"Hello, {name}!"
