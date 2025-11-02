from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    value: float

@app.get("/")
async def read_root():
    return {"message": "Hello World"}

@app.get("/hello")
def say_hello(name: str = "stranger"):
    return {"message": f"Hello, {name}!"}

@app.post("/items")
def create_item(item: Item):
    return {"message": f"Item '{item.name}' with value {item.value} was received."}
