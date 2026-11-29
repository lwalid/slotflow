from fastapi import FastAPI
import  uvicorn

app = FastAPI(description='app to manage reservation')


@app.get('/')
async def welcome():
    return {"message": "hello world, bonjout tout le monde, salam"}

if __name__ == '__main__':
    uvicorn.run(app, port=9000)