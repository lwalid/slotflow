from fastapi import FastAPI
import  uvicorn
import os

app = FastAPI(description='app to manage reservation')


@app.get('/')
async def welcome():

    return {"message": "salut tout le monde, salam labass"}

if __name__ == '__main__':
    uvicorn.run(app, port=9000)