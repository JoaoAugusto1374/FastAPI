from fastapi import FastAPI, Response, status, APIRouter
from datetime import UTC, datetime
from pydantic import BaseModel
from schema.post import PostIn
from views.post import PostOut 

router = APIRouter()

fake_db = [
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com django", "date": datetime.now(UTC), "published": True},
    {"title": "Criando uma aplicação com flask", "date": datetime.now(UTC), "published": True},
]


@router.post('/posts/') # cria um post com esse parâmetro que é um objeto de Post.
def create_post(post: PostIn, response_model = PostOut, status_code = status.HTTP_201_created):
    return post 


@router.get("/posts", response_model = list[PostOut]) 
def read_posts(published: bool, skip: int = 0, limit: int = len(fake_db)):
    return [post for post in fake_db[skip : skip + limit] if post["published"] is published]

@router.get('/posts/{framework}', response_model = PostOut) #recebendo dinamicante um atributo via path, passagem na função e no retorno
def read_root(framework: str): # se coloco : tipo, eu deixo um parametro tipado.
    return { 
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
            {"title": f"Internacionalizando uma api", "date": datetime.now(UTC)}
        ]
    } 

