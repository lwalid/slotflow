import uvicorn
from fastapi import FastAPI

app = FastAPI(description="app to manage reservation")


@app.get("/")
async def welcome():

    return {"message": "salut tout le monde"}


if __name__ == "__main__":
    uvicorn.run(app, port=9000)
