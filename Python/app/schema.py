from pydantic import BaseModel

class NoteCreate(BaseModel):
    title: str
    content: str

class NoteRead(BaseModel):
    id: int
    title: str




    # class User(BaseModel):
#     id:str
#     name:str
#     email:str

# class Product(BaseModel):
#     id:int
#     name:str
#     description : str
#     price : float
#     category : str 
# 
# 