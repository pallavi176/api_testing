from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Put Metod

user_db = {
    1: {"name": "Alice", "age": 30},
    2: {"name": "Bob", "age": 25},
    3: {"name": "Charlie", "age": 35}
}

class User(BaseModel):
    name: str
    age: int

@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "User updated Successfully" , "user": user_db[user_id]}
    else:
        return {"message": "User not found"}

# Delete Method
@app.delete("/user_db/data/v1/delete/{user_id}")
def delete_user(user_id: int):
    if user_id in user_db:
        print("User ID to be deleted:", user_id)
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}
    