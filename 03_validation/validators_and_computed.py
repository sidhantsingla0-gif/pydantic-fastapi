from pydantic import BaseModel, Field,model_validator,field_validator,computed_field

"""class User(BaseModel):
    username : str


    @field_validator('username')
    def username_length(cls,v):
        if len(v) < 4 :
            raise ValueError("username must be at least 4 characters")
        return v

class SignUp(BaseModel):
    password : str
    confirm_password : str

    @model_validator(mode='after')
    def password(cls,values):
        if values.password == values.confirm_password:
            raise ValueError("password dont match")
        return values

class Product(BaseModel):
    price: float
    quantity;int

    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity"""


class Booking(BaseModel):
    user_id: int
    room_id : int
    nights : int = Field(
        ...,
        ge=1
    )
    rate_per_night : float


    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night