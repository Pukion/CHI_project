from fastapi import FastAPI 
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Field, Session, SQLModel, create_engine
from pathlib import Path
from sqlalchemy import Column, String
from google import genai 
import os 
from dotenv import load_dotenv
import sys

load_dotenv()

categories = ["General Complaint", 
              "Sanitation", "Road", "Community",
              "Safety"]

prompt = "This is city council website. We have a form where citizens can provide some feedback or report anything to us. We want to categorise their messages between these categories " \
"(General Complaint, Sanitation, Road, Community, Safety). However, if you think that the message does not fit it any of the categories you can categorise it as 'Other'" \
"And if you think that the message is a mistake (random characters) or completely unrelated please categorise it as 'Delete'. Now read carefully through the message and provide one word answer which will be the category that citizen message fits best."

app = FastAPI()
client = genai.Client()

origins = [
    "http://localhost:5173",
]

current_path = Path(__file__).resolve().parent
backend_folder_path = current_path.parent
sqlite_file_path = backend_folder_path / "database.db"
sqlite_url = f"sqlite:///{sqlite_file_path}"
engine = create_engine(sqlite_url, echo=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Item(BaseModel):
    message: str 

@app.post("/user_input/")
async def create_item(item: Item):
    print(item.message)
    currentCategory = ai_request(item.message)
    currentCategory = assign_category(currentCategory)

    if currentCategory == "Delete":
        return "Item Deleted"
    else:
        create_heroes(item.message, currentCategory)
    return item 

class Hero(SQLModel, table=True):
    __tablename__ = "Demo_Table"
    ID: int | None = Field(default=None, primary_key=True)
    User_Message: str 
    Category: str

def create_heroes(userInput, AICategory):
    hero_1 = Hero(User_Message=userInput, Category=AICategory)
    with Session(engine) as session:
        session.add(hero_1)
        session.commit()

def assign_category(verifyCategory):
    if verifyCategory in categories:
        return verifyCategory
    elif verifyCategory == "Delete":
        return "Delete"
    else: 
        return "Not Assigned"

def ai_request(parsedForm: str):
    interaction = client.interactions.create(
        model="gemini-2.5-flash",
        input=prompt + "   " + parsedForm
    )
    print(interaction.output_text)
    return interaction.output_text

