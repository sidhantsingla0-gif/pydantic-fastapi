from pydantic import BaseModel

"""class User(BaseModel):
    id : int
    name : str
    is_Active : bool

input_data = {
    "id" : 101,
    "name" : "sid",
    "is_Active" : True
}

user = User(**input_data)

print(user)"""



# create a product model

class Product(BaseModel):
    id: int
    name: str
    price : float
    in_stock : bool