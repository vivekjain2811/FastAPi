from fastapi import FastAPI,Depends,HTTPException,status
import models
from pydantic import BaseModel
from database import engine,get_db
from sqlalchemy.orm import Session
import hashing
app=FastAPI()
models.Base.metadata.create_all(bind=engine)
class Task(BaseModel):
    title:str
    body:str
class ShowBlog(BaseModel):
    title:str
    class Config():
        orm_mode=True
class User(BaseModel):
    name:str
    email:str
    password:str
class ShowUser(BaseModel):
    name:str
    email:str
    class Config():
        orm_mode=True

@app.post("/blog",tags=["blog"])
def create (detail:Task,db:Session=Depends(get_db)):
    new_blog=models.Blog(title=detail.title,body=detail.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog
@app.get("/blog",tags=["blog"])
def all(db:Session=Depends(get_db)):
    blogs=db.query(models.Blog).all()
    return blogs
@app.get("/blog/{id}",tags=["blog"],response_model=ShowBlog)
def show(id:int,db:Session=Depends(get_db)):
    blog=db.query(models.Blog).filter(models.Blog.id==id).first()
    if blog is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return blog
@app.delete("/blog/{id}",tags=["blog"])
def destroy(id:int,db:Session=Depends(get_db)):
    db.query(models.Blog).filter(models.Blog.id==id).delete(synchronize_session=False)
    db.commit()
    return "done"
@app.patch("/blog/{id}",tags=["blog"])
def update(id:int,data:Task,db:Session=Depends(get_db)):
    db.query(models.Blog).filter(models.Blog.id==id).update(data.dict())
    db.commit()
    return "updated succesfuly"
@app.post("/user",tags=["users"],response_model=ShowUser)
def crete_user(request:User,db:Session=Depends(get_db)):

    new_user=models.User(name=request.name,email=request.email,password=hashing.Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/user/{id}",tags=["users"],response_model=ShowUser)
def get_user(id:int,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(status_code=404,detail="nhi mila")
    return user

    

