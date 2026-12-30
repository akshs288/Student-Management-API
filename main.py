from fastapi import FastAPI
import json

app = FastAPI()

@app.post('/users')
def users(name:str,interest:str,college_or_company:str,experience:int,email:str,skills:list[str]):
    with open("data.json","r") as f:
        data = json.load(f)
    
    with open("data.json","a") as g:
        data["name"] = name
        data["interest"] = interest
        data["college_or_company"] = college_or_company
        data['experi'] = experience
        data["email"] = email
        data["skills"] = skills
        
        json.dump(data,g)

    
