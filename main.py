from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def index() -> dict:
    return {'data': {'name':'Sai Eain Khant'}}

@app.get('/about')
def about() -> dict:
    return {'data': 'about page'}
