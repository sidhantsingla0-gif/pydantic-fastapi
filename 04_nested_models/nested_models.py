from typing import List,Optional
from pydantic import BaseModel

"""class Address(BaseModel):
    street : str
    city: str
    postal : str

class User(BaseModel):
    id:int
    name:str
    address:Address

class Comment(BaseModel):
    id:int
    content:str
    replies:Optional[List['Comment']] = None

Comment.model_rebuild()


address = Address(
    street= "123some",
    city="palwal",
    postal="1010"
)

user = User(
    id=1,
    name= 'sid',
    address= address
)

comment = Comment(
    id=1,
    content="he is the great",
    replies=[
        Comment(
            id= 2,
            content="reply1"),
            Comment(
                id=3,
                content="reply 2"
            )
    ]
)
"""



class Lesson(BaseModel):
    lesson_id:int
    topic : str


class Module(BaseModel):
    module_id : int
    name : str
    lesson : List[Lesson]


class Course(BaseModel):
    course_id : int
    tittle : str
    module : List[Module]