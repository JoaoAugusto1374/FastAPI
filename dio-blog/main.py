from fastapi import FastAPI

app = FastAPI() # instancia o objeto do fastAPI app através da classe fastapi

@app.get('/')
def read_root():
    return {'message': "Hello Wolrd!!"} #retorno dicionario porque vai converter pra json, ele recarrega na hora

