from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserName(BaseModel):
    name: str

@app.get("/")
def read_root():
    return {"message": "Welcome to Shree API"}

@app.post("/welcome")
def welcome(user: UserName):
    """
    API1: Welcome endpoint
    Takes the name of user and sends welcome message
    """
    return {"message": f"Welcome {user.name}!!"}

@app.post("/goodbye")
def goodbye(user: UserName):
    """
    API2: Goodbye endpoint
    Takes the name of user and sends goodbye message
    """
    return {"message": f"Goodbye {user.name}!!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)