
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# Home API
@app.get("/")
def home():
    return {
        "users": ["ram", "shyam", "hari"]
    }

# About API
@app.get("/about")
def about():
    return {
        "message": "This is my first FastAPI project"
    }
