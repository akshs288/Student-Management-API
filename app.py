from fastapi import FastAPI
import json

app = FastAPI()

@app.post('/users')
def users(name:str,interest:str,college_or_company:str,experience:float,email:str,skills:list[str]):
    with open("data.json","r") as f:
        data = json.load(f)
    
    student_data = {}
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
users("Aksh Sharma","Data Science","Netflix",2.0,"aksht098@gmail.com",['Python','Pandas','Numpy'])

