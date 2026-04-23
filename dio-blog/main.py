from fastapi import FastAPI
from datetime import UTC, datetime

app = FastAPI() # instancia o objeto do fastAPI app através da classe fastapi

@app.get('/posts/{framework}') #recebendo dinamicante um atributo via path, passagem na função e no retorno
def read_root(framework: str): # se coloco : tipo, eu deixo um parametro tipado.
    return { 
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
            {"title": f"Internacionalizando uma api", "date": datetime.now(UTC)}
        ]
    } 



