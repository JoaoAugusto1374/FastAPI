from fastapi import FastAPI
from datetime import UTC, datetime
from pydantic import BaseModel

app = FastAPI() # instancia o objeto do fastAPI app através da classe fastapi

fake_db = [
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC), "published": True},
]

class Post(BaseModel): #classe que vai definir o tipo de parametro que será passado no body da requisição
    title: str 
    date: datetime = datetime.now(UTC)
    published: bool = False 



@app.post('/posts/') # cria um post com esse parâmetro que é um objeto de Post.
def create_post(post: Post):
    return post 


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



