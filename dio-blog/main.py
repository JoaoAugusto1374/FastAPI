from fastapi import FastAPI
from controlers.post import post

app = FastAPI() # instancia o objeto do fastAPI app através da classe fastapi
app.include_router(post.router)

