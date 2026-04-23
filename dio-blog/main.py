from fastapi import FastAPI
from datetime import UTC, datetime

app = FastAPI() # instancia o objeto do fastAPI app através da classe fastapi

fake_db = [
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC), "published": True},
]


@app.get("/posts") 
def read_posts(published: bool, skip: int = 0, limit: int = len(fake_db)):
    return [post for post in fake_db[skip : skip + limit] if post["published"] is published]


@app.get('/posts/{framework}') #recebendo dinamicante um atributo via path, passagem na função e no retorno
def read_root(framework: str): # se coloco : tipo, eu deixo um parametro tipado.
    return { 
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
            {"title": f"Internacionalizando uma api", "date": datetime.now(UTC)}
        ]
    } 



