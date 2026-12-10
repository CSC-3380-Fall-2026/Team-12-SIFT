#this is the fastapi/python model side, once postgresql is set up completely a sql file will handle 
#actual database table creation and saving. more research needed on that end, but from my current research 
#and understadning this should be an ok starting point to begin the database stuff in sql next week

#restrict different types to be used in dif cases
from typing import Literal
#unique id gen (MORE RESEARCH NEEDED)
from uuid import UUID

from pydantic import BaseModel, Field, model_validator
from pydantic import EmailStr

#a class for media with an id that is either an image or file of text to be added in a pin
class Media(BaseModel):
    id: UUID
    media_type: Literal["image", "document"]
    filename: str
    content_type: str
    size_bytes: int = Field(ge=0)

#a class for pins consisting of media or a typed note to be added into a workspace 
#with a location (x,y) on the board and id
#text files are uploadable media, notes will be made and edited in site, therefore they r different
class Pin(BaseModel):
    id: UUID
    item_type: Literal["media", "note"]
    x: float
    y: float
    media_id: UUID | None = None
    note_content: str | None = None
    placed: bool = False
    width: float = Field(default=185, gt=0)
    height: float = Field(default=130, gt=0)

#this checks for correct info for different pin types, 
#media cannot have note content and notes cant have media ids ()
#this type of validation is a little lost on me so this may be wrong, might need updates 
#and more implementations for other checks elsewhere but i want to start with this
    @model_validator(mode="after")
    def check_item_type(self):
        if self.item_type == "media":
            if self.media_id is None:
                raise ValueError("media id needed")
            if self.note_content is not None:
                raise ValueError("media pins cannot have note content")
        elif self.item_type == "note":
            if not self.note_content or not self.note_content.strip(): 
                raise ValueError("note content needed")
            if self.media_id is not None:
                raise ValueError("note pins cannot have media ids")
        return self

class Point(BaseModel):
    x: float
    y: float

class StrokeCreate(BaseModel):
    points: list[Point] = Field(min_length=2, max_length=5000)

class Stroke(BaseModel):
    id: UUID
    points: list[Point]

#a class for a workspace that has a name, id, and consists of pins in a list
class Workspace(BaseModel):
    id: UUID
    name: str
    pins: list[Pin] = Field(default_factory=list)
    strokes: list[Stroke] = Field(default_factory=list)

class WorkspaceCreate(BaseModel):
    name: str = Field(min_length=1)

class WorkspaceUpdate(BaseModel):
    name: str = Field(min_length=1)

class WorkspaceSummary(BaseModel):
    id: UUID
    name: str # this is used by the GET endpoint in /workspaces to list boards without having to load every single pin

class PinCreate(BaseModel):
    item_type: Literal["media", "note"]
    x: float = 0
    y: float = 0
    placed: bool = False
    width: float = Field(default=185, gt=0)
    height: float = Field(default=130, gt=0)
    media_id: UUID | None = None
    note_content: str | None = None

    # this is the same rule applied as on Pin (see above)
    # ensures that media cannot have note content
    # also, notes cannot have media id values
    @model_validator(mode="after")
    def check_item_type(self):
        if self.item_type == "media":
            if self.media_id is None:
                raise ValueError("media id needed")
            if self.note_content is not None:
                raise ValueError("media pins cannot have note content")
        elif self.item_type == "note":
            if not self.note_content or not self.note_content.strip(): 
                raise ValueError("note content needed")
            if self.media_id is not None:
                raise ValueError("note pins cannot have media ids")
        return self

# allows the PATCH endpoint in /pins to handle dragging, board-tray toggling, and persistent edits
class PinUpdate(BaseModel):
    item_type: Literal['media', 'note'] | None = None
    x: float | None = None
    y: float | None = None
    placed: bool | None = None
    width: float | None = Field(default=None, gt=0)
    height: float | None = Field(default=None, gt=0)
    media_id: UUID | None = None
    note_content: str | None = None

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str