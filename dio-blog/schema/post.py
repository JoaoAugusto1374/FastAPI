from pydantic import BaseModel
from datetime import datetime, UTC

class PostIn(BaseModel): #aqui é uma data class de entrada de dados bro
    title: str 
    date: datetime = datetime.now(UTC)
    published: bool = False 
    
