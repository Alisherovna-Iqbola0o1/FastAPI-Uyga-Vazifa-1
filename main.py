from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel


app = FastAPI()


class Mevalar(BaseModel):
    name : str
    description : Optional[str] = None
    price : float



@app.get("/")
def index():
    return {"message" : "asosiy bolim"}


@app.get("/about")
def about():
    return {"message" : "about page"}
    

@app.get("/contact")
def contact_page():
    return {"message": "contact page"}

@app.get("/me")
def me_page():
    return {"message": "bu mening sahifam"}

@app.get("/student/{ism}")
def student(ism: str):
    return {"message": f"salom {ism}"}

@app.get("/qidirish/")
def search(s: int):
    return {"message": f"siz {s} izladingiz"}

@app.post("/meva-yaratish")
def create_meva(meva: Mevalar):
    return {
        "message": f"{meva.name} meva yaratildi",
        "price": meva.price
    }




