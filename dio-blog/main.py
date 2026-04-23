from fastapi import FastAPI
from datetime import UTC, datetime

app = FastAPI() # instancia o objeto do fastAPI app através da classe fastapi

fake_db = [
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC)},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC)},
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC)},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC)},
]


@app.get("/posts") #passagem de query parameter, uma forma de paginação nessa lista, mudando os valores do skip e limit
def read_posts(skip: int = 0, limit: int = len(fake_db)):
    return fake_db[skip : skip + limit]


@app.get('/posts/{framework}') #recebendo dinamicante um atributo via path, passagem na função e no retorno
def read_root(framework: str): # se coloco : tipo, eu deixo um parametro tipado.
    return { 
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
            {"title": f"Internacionalizando uma api", "date": datetime.now(UTC)}
        ]
    } 



