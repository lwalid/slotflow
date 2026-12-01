from fastapi import FastAPI
import  uvicorn
import os

app = FastAPI(description='app to manage reservation')


@app.get('/')
async def welcome():
    app_env = os.getenv("APP_ENV", "development")
    return {"message": f"hello world, from {app_env} env"}

if __name__ == '__main__':
    uvicorn.run(app, port=9000)