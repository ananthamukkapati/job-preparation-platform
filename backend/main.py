from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "My backend is working!"}
    
@app.get("/")
def home():
    return {"message": "Welcome"}

@app.get("/about")
def about():
    return {"message": "AI Job Preparation Platform"}    

@app.get("/users")
def get_users():
    return {
        "users": [
            {"id": 1, "name": "User1"},
            {"id": 2, "name": "User2"}
        ]
    }

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id
    }