from fastapi import FastAPI, Depends, Response , status , HTTPException
# from fastapi.params import Body
from typing import Optional, List
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from . import models, schemas, utils
from .database import engine ,get_db
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from .routers import post, user, auth, vote
from .config import settings
from fastapi.middleware.cors import CORSMiddleware


#models.Base.metadata.create_all(bind=engine) # create all the tables in the database 
# if they don't exist already using sqlalchemy. 

app =FastAPI()

origins = ["https://www.google.com", "https://www.youtube.com", "http://localhost:3000", "http://localhost:8000"]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)




# while True:

#     try:
#         conn = psycopg2.connect(host = 'localhost' , database = 'fastapi' , 
#                                 user = 'postgres' , password = 'root', cursor_factory= RealDictCursor)

#         cursor = conn.cursor()
#         print("Database connection was successfull!")
#         break

#     except Exception as e:
#         print("Connection failed")
#         print("error: " , e)
#         time.sleep(2)

# my_posts = [{"title" : "title of post 1" , "content": "ocntent of post 1" , "id": 1},
#             {"title" : "fav food" , "content": "ur mom" , "id": 2}]

# def find_post(id):
#     for p in my_posts:
#         if(p["id"] == id):
#             return p

# def find_index_post(id):
#     for i,p in enumerate(my_posts):
#         if(p['id'] == id):
#             return i


@app.get("/")
def root():
    return {"message": "Hello World"} 

# @app.get("/sqlalchemy")
# def test_posts(db: Session = Depends(get_db)):

#     posts = db.query(models.Post).all()
#     return {"data" :posts}


