from fastapi import FastAPI

app = FastAPI()

@app.post('/users')
def users(name:str,interest:str,college_or_company:str,experi:int):
    

