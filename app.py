from fastapi import FastAPI,HTTPException
import json


app = FastAPI()

def load_data():
    with open("data.json","r") as g:
        data = json.load(g)
    return data

def save_data(data):
    with open("data.json","w") as g:
        json.dump(data,g)

@app.post('/users')
def users(user_id:int,name:str,interest:str,college_or_company:str,experience:float,email:str,skills:list[str]):
    
    data = load_data()
    student_data = {}
    student_data["user_id"] = user_id
    student_data["name"] = name
    student_data["interest"] = interest
    student_data["college_or_company"] = college_or_company
    student_data['experi'] = experience
    student_data["email"] = email
    student_data["skills"] = skills

    data.append(student_data)
    
    with open("data.json","w") as g:
        json.dump(data,g)

    return data

@app.get("/users/{user_id}")
def get_detail(user_id:int):
    data = load_data()

    for i in data:
        if i["user_id"] == user_id:
            return i
    else:
        raise HTTPException(404,"User is ")

@app.delete("/users/{user_id}")
def delete_record(user_id):
    updated_data = []
    data_loaded = load_data()
    for i in data_loaded:
        if i["user_id"] != user_id:
            updated_data.append(i)

    if len(updated_data) == len(data_loaded):
        raise HTTPException(status_code=404,detail="Not found the details")
    
    save_data(updated_data)


